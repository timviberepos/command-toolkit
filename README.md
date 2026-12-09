# Command Toolkit

A small GUI that lists essential system and network commands, explains what each one does, and runs it in a terminal window with one click. Built for IT support and networking practice.

- **Windows 11:** PowerShell + WinForms app (no install needed)
- **Linux and macOS:** Python + Tkinter app

Commands are grouped into **Network**, **Disk & Repair** and **System**, with search and category filters. Commands that need a target (for example `tracert` or `ping`) ask for it first. Commands that need administrator rights ask for elevation, and risky ones ask for confirmation.

## Files

| File | Purpose |
|---|---|
| `CommandToolkit.ps1` | The Windows app |
| `Launch-CommandToolkit.bat` | Double-click launcher for Windows (keep it in the same folder as the `.ps1`) |
| `command_toolkit.py` | The Linux and macOS app |

## Usage

### Windows 11
1. Download `CommandToolkit.ps1` and `Launch-CommandToolkit.bat` into the same folder.
2. Double-click `Launch-CommandToolkit.bat`.
3. If SmartScreen warns you, choose **More info > Run anyway**.

### Linux / macOS
```
python3 command_toolkit.py
```
Tkinter is required:

| System | Install |
|---|---|
| Debian / Ubuntu / Mint | `sudo apt install python3-tk` |
| Fedora | `sudo dnf install python3-tkinter` |
| Arch / Manjaro | `sudo pacman -S tk` |
| macOS | included with python.org Python, or `brew install python-tk` |

## Adding your own commands

**Windows** (`CommandToolkit.ps1`):
```powershell
Add-Cmd 'Network' 'Ping' 'ping {0}' 'Description shown in the app.' $false 'Prompt text:' '8.8.8.8'
```
Arguments in order: category, name, command, description, needs admin, prompt text, default value. Use `{0}` where the user's input should go.

**Linux / macOS** (`command_toolkit.py`):
```python
add("Network", "Ping", "ping -c 4 {0}", "Description shown in the app.",
    prompt="Enter a host:", default="8.8.8.8")
```

## Safety

Read each description before running a command. Some commands change your system (for example `netsh winsock reset`, `chkdsk /f /r`, or package updates). User input is validated and quoted before it is passed to the shell, but you run everything at your own risk.

## License

MIT (add a `LICENSE` file from GitHub's license template to make this official).
