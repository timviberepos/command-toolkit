#!/usr/bin/env python3
"""
Command Toolkit for Linux and macOS
-----------------------------------
Pick a command, read what it does, press Run (or Enter / double-click).
The command opens in a terminal window so you can see the output.

Run it with:   python3 command_toolkit.py

Needs Tkinter:
  Debian/Ubuntu/Mint : sudo apt install python3-tk
  Fedora             : sudo dnf install python3-tkinter
  Arch/Manjaro       : sudo pacman -S tk
  macOS              : included with python.org Python (or: brew install python-tk)
"""
import platform
import re
import shlex
import shutil
import subprocess
import sys

try:
    import tkinter as tk
    from tkinter import messagebox, simpledialog, ttk
except ImportError:
    sys.exit("Tkinter is missing. See the install hints at the top of this file.")

OS = platform.system()  # 'Linux' or 'Darwin'
if OS not in ("Linux", "Darwin"):
    sys.exit("This version is for Linux and macOS. On Windows use CommandToolkit.ps1.")

COMMANDS = []


def add(cat, name, cmd, desc, sudo=False, prompt=None, default="", caution=False):
    COMMANDS.append(dict(cat=cat, name=name, cmd=cmd, desc=desc, sudo=sudo,
                         prompt=prompt, default=default, caution=caution))


# =====================================================================
#  LINUX COMMANDS
# =====================================================================
if OS == "Linux":
    N, D, S = "Network", "Disk & Repair", "System"

    add(N, "Traceroute", "command -v traceroute >/dev/null && traceroute {0} || tracepath {0}",
        "Traces the route your traffic takes to a host, hop by hop, with latency per hop. Finds where a connection slows down or dies. Falls back to tracepath if traceroute is not installed.",
        prompt="Enter a host name or IP to trace:", default="google.com")
    add(N, "Ping", "ping -c 4 {0}",
        "Sends 4 test packets to a host to check it is reachable and how long replies take (latency and packet loss).",
        prompt="Enter a host name or IP to ping:", default="8.8.8.8")
    add(N, "IP addresses (full)", "ip addr show",
        "Shows every network interface with its IP addresses, MAC address and state. The modern replacement for ifconfig.")
    add(N, "IP addresses (brief)", "ip -br addr",
        "Compact one-line-per-interface view of your IP addresses.")
    add(N, "Local IP only", "hostname -I",
        "Prints just this PC's local IP address(es).")
    add(N, "Public IP", "curl -s https://ifconfig.me; echo",
        "Shows the IP address websites see when you connect (your router's public address).")
    add(N, "Routing table", "ip route",
        "Shows the routing table: your default gateway and how traffic is directed.")
    add(N, "Listening ports", "sudo ss -tulpn",
        "Lists every TCP/UDP port this PC is listening on and the program that owns it. Needs sudo to show program names.", sudo=True)
    add(N, "Active connections", "sudo ss -tunap",
        "Lists current network connections with the process behind each one (the modern netstat).", sudo=True)
    add(N, "ARP / neighbours", "ip neigh",
        "Shows the IP-to-MAC table of devices your PC recently talked to on the local network.")
    add(N, "DNS lookup", "command -v dig >/dev/null && dig {0} || nslookup {0}",
        "Queries DNS to translate a domain name to an IP address. Useful for diagnosing DNS problems.",
        prompt="Enter a domain name:", default="google.com")
    add(N, "DNS status", "resolvectl status",
        "Shows which DNS servers each interface is using (systemd-resolved).")
    add(N, "Flush DNS cache", "sudo resolvectl flush-caches && echo 'DNS cache flushed.'",
        "Clears the DNS cache. Fixes stale or wrong DNS results. Works on systems using systemd-resolved.", sudo=True)
    add(N, "Port check", "nc -zv {0} 443",
        "Checks whether TCP port 443 on a host is open and reachable (needs netcat installed).",
        prompt="Enter a host name or IP (tests port 443):", default="google.com")
    add(N, "Network devices (NetworkManager)", "nmcli device status",
        "Lists network devices and whether they are connected.")
    add(N, "Nearby Wi-Fi networks", "nmcli dev wifi list",
        "Scans and lists nearby Wi-Fi networks with signal strength and security.")
    add(N, "Saved connections", "nmcli connection show",
        "Lists all network connection profiles saved on this PC.")
    add(N, "Interface statistics", "ip -s link",
        "Shows packets sent/received and errors per interface. Handy for spotting a bad cable or dropped packets.")
    add(N, "Restart NetworkManager", "sudo systemctl restart NetworkManager && echo 'Restarted.'",
        "CAUTION: Restarts the network service. Fixes many connection glitches, but you will briefly disconnect.", sudo=True, caution=True)

    add(D, "Disk space", "df -hT",
        "Shows used and free space on every mounted file system, with file system type.")
    add(D, "Block devices", "lsblk -f",
        "Tree of all disks and partitions with file system, label, UUID and mount point.")
    add(D, "Partition tables", "sudo fdisk -l",
        "Lists every disk with its partition layout and size.", sudo=True)
    add(D, "Biggest folders in home", "du -h --max-depth=1 ~ 2>/dev/null | sort -hr | head -20",
        "Finds what is eating your disk space: the 20 largest folders inside your home directory.")
    add(D, "Inode usage", "df -i",
        "Shows inode usage. A disk can be 'full' even with free space if it runs out of inodes.")
    add(D, "Disk health (SMART)", "sudo smartctl -H -A {0}",
        "Reads the drive's SMART health data to spot a failing disk. Needs the smartmontools package. Works for SATA (/dev/sda) and NVMe (/dev/nvme0n1).",
        sudo=True, prompt="Enter the disk device:", default="/dev/sda")
    add(D, "File system check (read-only)", "sudo fsck -n {0}",
        "Checks a partition for file system errors WITHOUT changing anything (-n). For reliable results the partition should be unmounted. Never run fsck repairs on a mounted partition.",
        sudo=True, prompt="Enter the partition to check:", default="/dev/sda1")
    add(D, "TRIM (SSD optimize)", "sudo fstrim -av",
        "Tells SSDs which blocks are free so they stay fast. The Linux equivalent of Windows 'Optimize drives'.", sudo=True)
    add(D, "Boot errors (journal)", "journalctl -p 3 -xb --no-pager | tail -50",
        "Shows the last 50 error-level messages since this boot. First place to look after a crash or failed service.")
    add(D, "Kernel errors", "sudo dmesg --level=err,warn | tail -50",
        "Shows recent kernel warnings and errors: driver problems, disk I/O errors, hardware faults.", sudo=True)
    add(D, "Failed services", "systemctl --failed",
        "Lists system services that failed to start.")
    add(D, "Package system check/repair",
        "if command -v apt >/dev/null; then sudo apt --fix-broken install && sudo dpkg --configure -a; "
        "elif command -v dnf >/dev/null; then sudo dnf check; "
        "elif command -v pacman >/dev/null; then sudo pacman -Dk; "
        "elif command -v zypper >/dev/null; then sudo zypper verify; "
        "else echo 'Package manager not recognised.'; fi",
        "Detects your package manager and checks or repairs broken or half-installed packages.", sudo=True)

    add(S, "OS and kernel info", "cat /etc/os-release; echo; uname -a",
        "Shows your distribution name and version plus the kernel version.")
    add(S, "CPU and memory", "lscpu | head -20; echo; free -h",
        "Summary of your processor and RAM/swap usage.")
    add(S, "GPU info", "lspci | grep -iE 'vga|3d|display'",
        "Shows your graphics card(s) as detected by the system.")
    add(S, "PCI devices", "lspci",
        "Lists all PCI hardware: graphics, network, audio, controllers.")
    add(S, "USB devices", "lsusb",
        "Lists connected USB devices.")
    add(S, "Serial number", "sudo dmidecode -t system | grep -E 'Manufacturer|Product Name|Serial Number|UUID'",
        "Shows your PC's manufacturer, model and serial number from the BIOS. Custom-built PCs may show a placeholder.", sudo=True)
    add(S, "Temperatures", "sensors",
        "Shows CPU and other sensor temperatures (needs the lm-sensors package).")
    add(S, "Uptime and logged-in users", "uptime; echo; who",
        "Shows how long the PC has been on, system load, and who is logged in.")
    add(S, "Top 15 processes by CPU", "ps aux --sort=-%cpu | head -15",
        "The 15 processes using the most CPU right now. Useful when the PC feels slow.")
    add(S, "Top 15 processes by memory", "ps aux --sort=-%mem | head -15",
        "The 15 processes using the most RAM right now.")
    add(S, "Live process monitor", "command -v htop >/dev/null && htop || top",
        "Interactive live view of processes (htop if installed, otherwise top). Press q to quit.")
    add(S, "Kill process (by PID)", "kill {0}",
        "Politely asks a process to stop. If it will not close, run it again via a terminal with kill -9. Get the PID from the process lists.",
        prompt="Enter the PID to stop:")
    add(S, "Running services", "systemctl list-units --type=service --state=running --no-pager",
        "Lists all services that are currently running.")
    add(S, "Scheduled tasks", "systemctl list-timers --no-pager; echo; crontab -l 2>/dev/null || echo '(no user crontab)'",
        "Shows systemd timers and your personal cron jobs.")
    add(S, "Recent logins", "last -n 20",
        "Shows the last 20 logins and reboots.")
    add(S, "Battery info", "upower -i $(upower -e | grep BAT)",
        "Shows battery charge, health and capacity (laptops).")
    add(S, "User accounts", r"getent passwd | awk -F: '$3>=1000 && $3<60000 {print $1}'",
        "Lists the normal user accounts on this PC.")
    add(S, "Update all packages",
        "if command -v apt >/dev/null; then sudo apt update && sudo apt upgrade; "
        "elif command -v dnf >/dev/null; then sudo dnf upgrade; "
        "elif command -v pacman >/dev/null; then sudo pacman -Syu; "
        "elif command -v zypper >/dev/null; then sudo zypper refresh && sudo zypper update; "
        "else echo 'Package manager not recognised.'; fi",
        "CAUTION: Detects your package manager and installs all available updates. You will be asked to confirm inside the terminal.", sudo=True, caution=True)

# =====================================================================
#  MACOS COMMANDS
# =====================================================================
else:
    N, D, S = "Network", "Disk & Repair", "System"

    add(N, "Traceroute", "traceroute {0}",
        "Traces the route your traffic takes to a host, hop by hop, with latency per hop. Finds where a connection slows down or dies.",
        prompt="Enter a host name or IP to trace:", default="google.com")
    add(N, "Ping", "ping -c 4 {0}",
        "Sends 4 test packets to a host to check it is reachable and how long replies take (latency and packet loss).",
        prompt="Enter a host name or IP to ping:", default="8.8.8.8")
    add(N, "ifconfig (all interfaces)", "ifconfig",
        "Shows every network interface with IP address, MAC address and status.")
    add(N, "Local IP (Wi-Fi/Ethernet)", "ipconfig getifaddr en0 || ipconfig getifaddr en1",
        "Prints your local IP address. en0 is usually Wi-Fi on a MacBook; en1 is tried as a fallback.")
    add(N, "Public IP", "curl -s https://ifconfig.me; echo",
        "Shows the IP address websites see when you connect (your router's public address).")
    add(N, "Network hardware ports", "networksetup -listallhardwareports",
        "Lists Wi-Fi, Ethernet and other network ports and their device names (en0, en1...).")
    add(N, "Wi-Fi details", "system_profiler SPAirPortDataType | head -40",
        "Shows your Wi-Fi card, current connection, channel, signal and security details.")
    add(N, "Network speed test", "networkQuality",
        "Built-in Apple speed test measuring download, upload and responsiveness (macOS 12 or newer).")
    add(N, "Routing table", "netstat -rn",
        "Shows the routing table: your default gateway and how traffic is directed.")
    add(N, "Listening ports", "sudo lsof -iTCP -sTCP:LISTEN -n -P",
        "Lists every TCP port this Mac is listening on and the program that owns it.", sudo=True)
    add(N, "Active connections", "netstat -an | grep ESTABLISHED",
        "Shows all currently established network connections.")
    add(N, "ARP table", "arp -a",
        "Shows the IP-to-MAC table of devices your Mac recently talked to on the local network.")
    add(N, "DNS lookup", "dig {0}",
        "Queries DNS to translate a domain name to an IP address. Useful for diagnosing DNS problems.",
        prompt="Enter a domain name:", default="google.com")
    add(N, "DNS configuration", "scutil --dns | head -40",
        "Shows which DNS servers and search domains your Mac is using.")
    add(N, "Flush DNS cache", "sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder; echo 'DNS cache flushed.'",
        "Clears the DNS cache. Fixes stale or wrong DNS results.", sudo=True)
    add(N, "Renew DHCP lease (Wi-Fi)", "sudo ipconfig set en0 DHCP && echo 'Lease renewed.'",
        "Requests a fresh IP address from the router. Fixes 'connected but no internet' problems. Assumes Wi-Fi is en0.", sudo=True)
    add(N, "Port check", "nc -zv {0} 443",
        "Checks whether TCP port 443 on a host is open and reachable.",
        prompt="Enter a host name or IP (tests port 443):", default="google.com")

    add(D, "List disks", "diskutil list",
        "Shows all disks, partitions and APFS volumes.")
    add(D, "Disk space", "df -h",
        "Shows used and free space on every mounted volume.")
    add(D, "Storage details", "system_profiler SPStorageDataType",
        "Detailed list of volumes: capacity, free space, file system, and whether each is internal or external.")
    add(D, "Disk health (SMART)", "diskutil info disk0 | grep -E 'Device / Media Name|Solid State|SMART Status'",
        "Shows the SMART health status of the internal disk (Verified means healthy).")
    add(D, "Verify startup volume", "sudo diskutil verifyVolume /",
        "Checks the startup volume for file system problems without changing anything.", sudo=True)
    add(D, "Disk Utility (First Aid)", "open -a 'Disk Utility'",
        "Opens Disk Utility. Select a volume and click First Aid to check and repair it.")
    add(D, "Biggest folders in home", "du -hd1 ~ 2>/dev/null | sort -hr | head -20",
        "Finds what is eating your disk space: the 20 largest folders inside your home folder.")
    add(D, "Local Time Machine snapshots", "tmutil listlocalsnapshots /",
        "Lists local snapshots that can silently take up lots of disk space.")
    add(D, "Rebuild Spotlight index", "sudo mdutil -E /",
        "CAUTION: Erases and rebuilds the Spotlight search index. Fixes broken search; indexing may slow the Mac for a while.", sudo=True, caution=True)

    add(S, "macOS version", "sw_vers",
        "Shows your macOS name, version and build number.")
    add(S, "Hardware overview + serial", "system_profiler SPHardwareDataType",
        "Shows model, chip, memory and your Mac's serial number.")
    add(S, "CPU and RAM", "sysctl machdep.cpu.brand_string hw.memsize",
        "Shows the processor name and the installed memory in bytes.")
    add(S, "Memory pressure", "memory_pressure",
        "Shows how much memory is in use and how stressed the memory system is.")
    add(S, "Uptime", "uptime",
        "Shows how long the Mac has been on and the system load.")
    add(S, "Top 15 processes by CPU", "ps aux -r | head -15",
        "The 15 processes using the most CPU right now. Useful when the Mac feels slow or the fans spin up.")
    add(S, "Top 15 processes by memory", "ps aux -m | head -15",
        "The 15 processes using the most RAM right now.")
    add(S, "Live process monitor", "top -o cpu",
        "Interactive live view of processes sorted by CPU. Press q to quit.")
    add(S, "Kill process (by PID)", "kill {0}",
        "Politely asks a process to stop. If it will not close, use kill -9 in a terminal. Get the PID from the process lists.",
        prompt="Enter the PID to stop:")
    add(S, "Battery status", "pmset -g batt",
        "Shows current charge level and whether the Mac is charging.")
    add(S, "Battery health", "system_profiler SPPowerDataType | grep -E 'Cycle Count|Condition|Maximum Capacity'",
        "Shows battery cycle count, condition and maximum capacity (MacBooks).")
    add(S, "Thermal state", "pmset -g therm",
        "Shows whether the Mac is being thermally throttled.")
    add(S, "Available software updates", "softwareupdate -l",
        "Lists macOS updates that are available to install.")
    add(S, "Recent system errors", "log show --last 10m --predicate 'messageType == error' | tail -30",
        "Shows the last error messages from the system log (past 10 minutes). Useful when troubleshooting crashes.")
    add(S, "Security status", "csrutil status; spctl --status; fdesetup status",
        "Shows System Integrity Protection, Gatekeeper and FileVault (disk encryption) status.")
    add(S, "Startup/launch items", "launchctl list | head -30",
        "Lists background services and launch agents currently loaded.")
    add(S, "Recent logins", "last -n 20",
        "Shows the last 20 logins and reboots.")
    add(S, "User accounts", "dscl . list /Users | grep -v '^_'",
        "Lists the user accounts on this Mac (system accounts hidden).")
    add(S, "Free up inactive memory", "sudo purge",
        "Flushes the disk cache and inactive memory. Occasionally useful for testing; rarely needed day to day.", sudo=True)

for i, c in enumerate(COMMANDS, 1):
    c["num"] = i


# =====================================================================
#  RUNNING COMMANDS IN A TERMINAL
# =====================================================================
def launch_linux(cmd):
    body = (f"printf '%s\\n\\n' {shlex.quote('> ' + cmd)}; {cmd}; echo; "
            f"read -rp 'Finished. Press Enter to close...' _")
    tail = ["bash", "-c", body]
    terminals = [
        ("gnome-terminal", ["gnome-terminal", "--"] + tail),
        ("ptyxis", ["ptyxis", "--"] + tail),
        ("kgx", ["kgx", "-e", shlex.join(tail)]),
        ("konsole", ["konsole", "-e"] + tail),
        ("xfce4-terminal", ["xfce4-terminal", "-x"] + tail),
        ("mate-terminal", ["mate-terminal", "-x"] + tail),
        ("tilix", ["tilix", "-e", shlex.join(tail)]),
        ("kitty", ["kitty"] + tail),
        ("alacritty", ["alacritty", "-e"] + tail),
        ("x-terminal-emulator", ["x-terminal-emulator", "-e"] + tail),
        ("xterm", ["xterm", "-e"] + tail),
    ]
    for exe, argv in terminals:
        if shutil.which(exe):
            subprocess.Popen(argv)
            return
    messagebox.showerror("No terminal found",
                         "Could not find a terminal emulator (gnome-terminal, konsole, xfce4-terminal, xterm...).")


def launch_mac(cmd):
    body = (f"clear; printf '%s\\n\\n' {shlex.quote('> ' + cmd)}; {cmd}; echo; echo 'Finished.'")
    esc = body.replace("\\", "\\\\").replace('"', '\\"')
    subprocess.Popen(["osascript",
                      "-e", f'tell application "Terminal" to do script "{esc}"',
                      "-e", 'tell application "Terminal" to activate'])


def run_item(item):
    if not item:
        return
    if item["caution"]:
        if not messagebox.askyesno(item["name"], item["desc"] + "\n\nRun it anyway?", icon="warning"):
            return
    cmd = item["cmd"]
    if item["prompt"]:
        v = simpledialog.askstring(item["name"], item["prompt"], initialvalue=item["default"], parent=root)
        if v is None or not v.strip():
            return
        v = v.strip()
        if not re.fullmatch(r"[\w.\-:/@ ]+", v):
            messagebox.showerror("Input rejected", "Use only letters, numbers, dots, dashes, colons and slashes.")
            return
        cmd = cmd.replace("{0}", shlex.quote(v))
    try:
        (launch_mac if OS == "Darwin" else launch_linux)(cmd)
    except Exception as e:  # noqa: BLE001
        messagebox.showerror("Error", f"Could not start the command.\n{e}")


# =====================================================================
#  UI
# =====================================================================
root = tk.Tk()
root.title(f"Command Toolkit - {'macOS' if OS == 'Darwin' else 'Linux'}")
root.geometry("1080x660")
root.minsize(900, 500)

style = ttk.Style()
if OS == "Linux" and "clam" in style.theme_names():
    style.theme_use("clam")

top = ttk.Frame(root, padding=(10, 10, 10, 0))
top.pack(fill="x")
ttk.Label(top, text="Search:").pack(side="left")
search_var = tk.StringVar()
search_entry = ttk.Entry(top, textvariable=search_var, width=32)
search_entry.pack(side="left", padx=(6, 12))
categories = ["All categories"] + list(dict.fromkeys(c["cat"] for c in COMMANDS))
cat_var = tk.StringVar(value=categories[0])
cat_box = ttk.Combobox(top, textvariable=cat_var, values=categories, state="readonly", width=20)
cat_box.pack(side="left")

main = ttk.Frame(root, padding=10)
main.pack(fill="both", expand=True)
main.columnconfigure(0, weight=3)
main.columnconfigure(1, weight=2)
main.rowconfigure(0, weight=1)

left = ttk.Frame(main)
left.grid(row=0, column=0, sticky="nsew")
tree = ttk.Treeview(left, columns=("num", "name", "cat", "sudo"), show="headings", selectmode="browse")
for col, title, width, anchor in (("num", "#", 40, "center"), ("name", "Command", 260, "w"),
                                  ("cat", "Category", 120, "w"), ("sudo", "Sudo", 55, "center")):
    tree.heading(col, text=title)
    tree.column(col, width=width, anchor=anchor, stretch=(col == "name"))
scroll = ttk.Scrollbar(left, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scroll.set)
tree.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")

right = ttk.LabelFrame(main, text="Details", padding=12)
right.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
name_lbl = ttk.Label(right, font=("TkDefaultFont", 13, "bold"), wraplength=380, justify="left")
name_lbl.pack(anchor="w")
desc_lbl = ttk.Label(right, wraplength=380, justify="left")
desc_lbl.pack(anchor="w", pady=(10, 10))
ttk.Label(right, text="Command that will run:").pack(anchor="w")
cmd_text = tk.Text(right, height=6, wrap="word", font="TkFixedFont", state="disabled")
cmd_text.pack(fill="x", pady=(4, 6))
sudo_lbl = ttk.Label(right, foreground="#c27400", wraplength=380, justify="left")
sudo_lbl.pack(anchor="w", pady=(0, 10))

btns = ttk.Frame(right)
btns.pack(fill="x")
run_btn = ttk.Button(btns, text="Run", state="disabled")
run_btn.pack(side="left", fill="x", expand=True, padx=(0, 6), ipady=6)
copy_btn = ttk.Button(btns, text="Copy command", state="disabled")
copy_btn.pack(side="left", fill="x", expand=True, ipady=6)
ttk.Label(right, text="Tip: double-click a command or press Enter to run it.",
          foreground="gray").pack(anchor="w", pady=(12, 0))


def selected_item():
    sel = tree.selection()
    return COMMANDS[int(sel[0]) - 1] if sel else None


def refresh(*_):
    q = search_var.get().strip().lower()
    cat = cat_var.get()
    tree.delete(*tree.get_children())
    for c in COMMANDS:
        if cat != "All categories" and c["cat"] != cat:
            continue
        if q and q not in f"{c['name']} {c['cmd']} {c['desc']}".lower():
            continue
        tree.insert("", "end", iid=str(c["num"]),
                    values=(c["num"], c["name"], c["cat"], "Yes" if c["sudo"] else ""))
    kids = tree.get_children()
    if kids:
        tree.selection_set(kids[0])
        tree.focus(kids[0])
    else:
        show_details()


def show_details(*_):
    item = selected_item()
    cmd_text.configure(state="normal")
    cmd_text.delete("1.0", "end")
    if item:
        name_lbl.configure(text=f"{item['num']}. {item['name']}")
        desc_lbl.configure(text=item["desc"])
        cmd_text.insert("1.0", item["cmd"])
        sudo_lbl.configure(text="Uses sudo: you will be asked for your password in the terminal." if item["sudo"] else "")
        run_btn.configure(state="normal")
        copy_btn.configure(state="normal")
    else:
        name_lbl.configure(text="")
        desc_lbl.configure(text="")
        sudo_lbl.configure(text="")
        run_btn.configure(state="disabled")
        copy_btn.configure(state="disabled")
    cmd_text.configure(state="disabled")


def copy_cmd():
    item = selected_item()
    if item:
        root.clipboard_clear()
        root.clipboard_append(item["cmd"])


run_btn.configure(command=lambda: run_item(selected_item()))
copy_btn.configure(command=copy_cmd)
search_var.trace_add("write", refresh)
cat_box.bind("<<ComboboxSelected>>", refresh)
tree.bind("<<TreeviewSelect>>", show_details)
tree.bind("<Double-1>", lambda e: run_item(selected_item()) if tree.identify_row(e.y) else None)
tree.bind("<Return>", lambda e: run_item(selected_item()))

refresh()
search_entry.focus_set()
root.mainloop()
