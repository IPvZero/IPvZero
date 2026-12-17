# IPvZero | Network automation labs

These are the scripts and playbooks I used in my [IPvZero YouTube tutorials](https://www.youtube.com/@IPvZero/videos). I wrote them for network engineers who know their way around a CLI and want to start automating familiar tasks.

**First lab?** Follow [Introduction to Nornir](https://www.youtube.com/watch?v=NntWc-VsmZA) with [the first script](https://github.com/IPvZero/IPvZero/blob/master/nornir-video/nornir_script1.py) open. Find the three NAPALM getters for device facts, interfaces and the ARP table. Before you run it, think about which show commands you would use to collect the same information.

## Running the refreshed Python examples

Following a recording? The [original scripts](https://github.com/IPvZero/IPvZero/tree/d3fd7fcc69e98c902794b39c97c425027582fa0e) preserve the lesson as published. The revised scripts keep the filenames, but some inputs and defaults have changed.

### Try the offline checks

From the repository root in a Python virtual environment, run the following. These checks use sample data and temporary files. They require no network devices.

```sh
python -m pip install "PyYAML>=6"
python test_lessons.py
python nornir_textfile_config_video/test_inventory.py
python nornir_textfile_config_video/generate_hosts.py
```

### Before connecting to a lab

- Work in a disposable lab copy. Review all addresses, credentials and configuration files. Keep your own secrets and output files out of Git. The original YAML and command files can contain lab credentials.
- Run scripts from their own lesson directory. Nornir examples follow the **Nornir 2.5** API. Use a compatible isolated environment with the relevant drivers and parsers. These examples use the built-in simple inventory with local `hosts.yaml`, `groups.yaml` and optional `defaults.yaml`. They ignore the old absolute paths in `config.yaml`. Bring your own inventory for `nornir_archive_multiple`.
- Configuration examples require **`--apply`** to push changes. Without it, the OSPF checks and switchport description examples still read from devices. The text-file examples list selected hosts and the input file. Inspect that file yourself. Applying changes can replace descriptions or change routing across the lab.
- NAPALM and Netmiko use `LAB_USERNAME` and `LAB_PASSWORD`. Netmiko also accepts `LAB_ENABLE_SECRET`. Confirm SWITCH2–SWITCH8 and R1–R8 resolve to your lab. The two BGP examples use `LAB_BGP_KEY` only when applying. Their plans assume the original R1–R8 or R1–R50 topology and a common AS.
- The Genie testbed generator prints placeholder credentials. Replace them locally. The two debugger lessons stop at a Python breakpoint so you can inspect `results`.
- Reports and backups use timestamped names. Protect the captured configurations as you would the device credentials. The broadcast lessons flag cumulative counters. Compare samples over time before inferring a storm.

## Find a lesson

The tables below pair videos with the code linked in their descriptions. Use GitHub’s **Go to file** to find a script by name.

### Collect and interpret device data

| Video | What you’ll practise | Code |
|---|---|---|
| [Netmiko](https://www.youtube.com/watch?v=FVRgz_euyMM) | Configure and check OSPF. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/Netmiko-video) |
| [Introduction to Genie](https://www.youtube.com/watch?v=THgHwS-zVt8) | Use a testbed to collect structured device data. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/Intro-To-Genie-Video) |
| [TextFSM](https://www.youtube.com/watch?v=Nvgcvsg6BTM) | Compare raw CLI output with parsed records. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/nornir_textFSM_video) |
| [Error detection](https://www.youtube.com/watch?v=reThiPcvTgY) | Inspect parsed `show interfaces` data for errors. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/Nornir-Genie-Parsers) |
| [Spreadsheets](https://www.youtube.com/watch?v=cm1GqG8kqpU) | Export parsed `show version` results to CSV. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/Automating_Spreadsheets) |

### Select devices and deploy configurations

| Video | What you’ll practise | Code |
|---|---|---|
| [Simple filtering](https://www.youtube.com/watch?v=dnvcg5Hi4S0) | Limit a task to part of your inventory. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/nornir_simple_filtering_video) |
| [Advanced filtering](https://www.youtube.com/watch?v=mlPdiM_jmUA) | Compare three ways to select hosts. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/Nornir_Advanced_Filtering) |
| [Templates](https://www.youtube.com/watch?v=3Y2-3RRyiww) | Generate device configurations from templates. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/Nornir_Templates_Video) |
| [Text files](https://www.youtube.com/watch?v=rE6t7M-3xOI) | Read the runbook that pushes configuration from a file. | [Script](https://github.com/IPvZero/IPvZero/blob/master/nornir_textfile_config_video/runbook1.py) |
| [OSPF and iBGP](https://www.youtube.com/watch?v=whNgQRBGVTs) | Follow the routing deployment across the lab topology. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/Nornir-BGP-OSPF) |
| [Over 1,200 iBGP peerings](https://www.youtube.com/watch?v=cB4loHBoufw) | Explore how the same workflow scales to a large peer mesh. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/1255_BGP_Peerings) |

**Text-file lab:** Run `python generate_hosts.py > hosts.yaml` in a fresh copy of the lesson directory. Replace the documentation addresses with lab addresses and supply local credentials. Review the SNMP, NTP and logging settings in `config_textfile` before applying.

### Test connectivity and keep records

| Video | What you’ll practise | Code |
|---|---|---|
| [Connectivity tests](https://www.youtube.com/watch?v=Vy-1m4i5X4E) | Repeat ping checks across devices. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/nornir_pinghunter) |
| [Backup archives](https://www.youtube.com/watch?v=GHuAcNRVJNk) | Compare two scripts for archiving device configurations. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/nornir_archive_video) |
| [Archiving telemetry](https://www.youtube.com/watch?v=VLOs6V-Xq5E) | Save multiple show-command outputs for later review. | [Script](https://github.com/IPvZero/IPvZero/blob/master/nornir_archive_multiple/archive-shows.py) |

### Ansible

| Video | What you’ll practise | Code |
|---|---|---|
| [Ansible and Jinja2](https://www.youtube.com/watch?v=37CBID_1oOY) | Render configurations from host and group variables. | [Folder](https://github.com/IPvZero/IPvZero/tree/master/jinja2video) |
| [Rapidfire troubleshooting](https://www.youtube.com/watch?v=ZX9R6EriuDA) | Capture a working configuration, then collect another for comparison. | [Snapshot](https://github.com/IPvZero/IPvZero/blob/master/Ansible%20Snapshotter.yml) · [Debugger](https://github.com/IPvZero/IPvZero/blob/master/Ansible%20Debugger.yml) |

## More examples by topic

These links pair related lessons and examples by subject. The files may differ from what appears on screen.

- [NAPALM device facts, interfaces and BGP](https://www.youtube.com/watch?v=1HZ3vmCV8Ps) · [NAPALM-video](https://github.com/IPvZero/IPvZero/tree/master/NAPALM-video)
- [IPv4 and IPv6 automation](https://www.youtube.com/watch?v=-W_6_-y6Upo) · [PythonDualStack](https://github.com/IPvZero/IPvZero/blob/master/PythonDualStack)
- [DHCP, HSRP, OSPF and STP](https://www.youtube.com/watch?v=FX5m50xfFyM) · [automating DHCP, HSRP, OSPF and STP](https://github.com/IPvZero/IPvZero/blob/master/automating%20DHCP%2C%20HSRP%2C%20OSPF%20and%20STP)
- [Cisco configuration with Ansible](https://www.youtube.com/watch?v=xw4IinFGVzA) · [Ansible-Playbook-YML](https://github.com/IPvZero/IPvZero/blob/master/Ansible-Playbook-YML)
