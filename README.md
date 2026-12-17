# IPvZero | Network automation labs

These are the scripts and playbooks I used in my [IPvZero YouTube tutorials](https://www.youtube.com/@IPvZero/videos). I wrote them for network engineers who know their way around a CLI and want to start automating familiar tasks.

**First lab?** Follow [Introduction to Nornir](https://www.youtube.com/watch?v=NntWc-VsmZA) with [the first script](https://github.com/IPvZero/IPvZero/blob/master/nornir-video/nornir_script1.py) open. Find the three NAPALM getters for device facts, interfaces and the ARP table. Before you run it, think about which show commands you would use to collect the same information.

## Before you run a lab

- Use an isolated lab and disposable credentials. Check the inventory, addresses and commands first. Some scripts push configuration as soon as they run.
- Start with [the environment setup walkthrough](https://www.youtube.com/watch?v=XQBZoy61j2g). Check the imports and local files in each lesson folder before installing dependencies.
- The examples follow the versions used when I recorded the videos. Several use Nornir 2 imports such as `nornir.plugins.tasks.networking`. If you're using Nornir 3, see [Introduction to Nornir 3](https://www.youtube.com/watch?v=e-ynGenf8pk) for the newer layout.
- Treat embedded credentials and disabled certificate or host-key checks as lab shortcuts. Use secure credential storage and verify peers outside the lab.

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

**Text-file lab:** The archived `generate_hosts.py` helper has a missing closing parenthesis on line 4. Use `for i in range(1, 11):` in your local copy.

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
