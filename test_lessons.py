"""Run from the repository root with python -m unittest -v test_lessons."""

import csv
import io
import os
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent


def lesson(name):
    return runpy.run_path(str(ROOT / name))


class LessonTests(unittest.TestCase):
    def test_imports(self):
        paths = [p for p in ROOT.glob("*/*.py") if not p.name.startswith("test_")]
        self.assertGreaterEqual(len(paths), 31)
        for p in paths:
            with self.subTest(path=p), redirect_stdout(io.StringIO()) as output:
                lesson(p)
                self.assertEqual(output.getvalue(), "")

    def test_apply_requires_opt_in(self):
        from unittest.mock import patch

        guarded = []
        for path in ROOT.glob("*/*.py"):
            parse = lesson(path).get("apply_requested")
            if parse:
                guarded.append(path)
                with patch("sys.argv", [path.name]):
                    self.assertFalse(parse())
                with patch("sys.argv", [path.name, "--apply"]):
                    self.assertTrue(parse())
        self.assertEqual(len(guarded), 13)

    def test_full_mesh(self):
        for folder, count in [("1255_BGP_Peerings", 50), ("Nornir-BGP-OSPF", 8)]:
            build = lesson(folder + "/underlay.py")["commands"]
            for i in range(1, count + 1):
                lines = build(f"R{i}", 65001, "sample")
                peers = [x.split()[1] for x in lines if "remote-as" in x]
                self.assertEqual(
                    peers, [f"10.10.10.{j}" for j in range(1, count + 1) if i != j]
                )
            with self.assertRaises(ValueError):
                build("R0", 65001, "sample")

    def test_testbed(self):
        data = lesson("Intro-To-Genie-Video/testbedscript.py")["build_testbed"]()
        self.assertEqual(len(data["devices"]), 10)
        self.assertEqual(
            data["devices"]["R10"]["connections"]["console"]["ip"], "192.0.2.10"
        )

    def test_ping(self):
        status = lesson("nornir_pinghunter/pinghunter.py")["ping_status"]
        for pct, expected in [
            (100, "reachable"),
            (60, "partial (60%)"),
            (0, "no replies"),
        ]:
            self.assertEqual(status(f"!!!..\nSuccess rate is {pct} percent"), expected)
        self.assertEqual(status("!!!"), "unknown")

    def test_ospf(self):
        for name in ["basic_ospf", "check_ospf"]:
            check = lesson("Netmiko-video/" + name + ".py")["has_ospf"]
            self.assertTrue(check("router ospf 1\nend"))
            self.assertFalse(check("hostname R1\nend"))
            with self.assertRaises(ValueError):
                check("% Invalid input")

    def test_switchports(self):
        for name in ["descriptions", "script-commented"]:
            describe = lesson("nornir_textFSM_video/" + name + ".py")["describe"]
            inputs = [{"interface": "Gi0/1", "admin_mode": "trunk"}]
            self.assertEqual(next(describe(inputs))[0], "interface Gi0/1")
            self.assertEqual(len(list(describe(inputs * 10))), 8)
            with self.assertRaises(TypeError):
                list(describe("unparsed"))

    def test_counters(self):
        inspect = lesson("Nornir-Genie-Parsers/interface.py")["inspect_counts"]
        self.assertEqual(
            list(inspect({"Gi4/1": {}})), [("Gi4/1", "counter unavailable")]
        )
        self.assertEqual(
            len(list(inspect({"Gi4/2": {"counters": {"in_broadcast_pkts": 5000}}}))), 1
        )

    def test_report(self):
        export = lesson("Automating_Spreadsheets/spreadsheet.py")["export"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "lab.csv"
            export(
                {
                    "B": SimpleNamespace(failed=True),
                    "A": SimpleNamespace(
                        failed=False, result={"version": {"hostname": "router"}}
                    ),
                },
                path,
            )
            with path.open() as stream:
                rows = list(csv.reader(stream))
            self.assertEqual(rows[1][:3], ["A", "incomplete", "router"])
            self.assertEqual(rows[2][1], "failed")
            with self.assertRaises(FileExistsError):
                export({}, path)

    def test_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path.cwd()
            try:
                os.chdir(tmp)
                for name in [
                    "nornir_archive_video/archive1",
                    "nornir_archive_video/archive2",
                    "nornir_archive_multiple/archive-shows",
                ]:
                    save = lesson(name + ".py")["save"]
                    args = ("R1", "stamp", "show version", "sample")
                    self.assertEqual(save(*args).read_text(), "sample")
                    with self.assertRaises(FileExistsError):
                        save(*args)
                    with self.assertRaises(ValueError):
                        save("../R1", *args[1:])
            finally:
                os.chdir(old)

    def test_commands(self):
        parse = lesson("nornir-video/nornir_script2.py")["parse_commands"]
        self.assertEqual(
            parse("show version, show clock"), ["show version", "show clock"]
        )
        with self.assertRaises(ValueError):
            parse("reload")


if __name__ == "__main__":
    unittest.main()
