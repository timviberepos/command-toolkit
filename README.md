# Command Toolkit

A simplified GUI that lists essential system and network commands, explains what each one does, automates and runs it in a terminal window with one click. Built with help from ChatGPT and Claude for IT support and networking practice.

- **Windows 11:** PowerShell + Exec (no install needed)
- **Linux and macOS:** Python + Tkinter app

Commands are grouped into **Network**, **Disk & Repair** and **System**, with search and category filters. Commands that need a target (for example `tracert` or `ping`) ask for it first. Commands that need administrator rights ask for elevation, and risky ones ask for confirmation.

## Files

| File | Purpose |
| --- | --- |
| `Command-Toolkit.exe` | Standalone Windows app with light and dark modes. |
| `Launch-CommandToolkit.bat` | Launches the PowerShell version. Keep it in the same folder as `CommandToolkit.ps1`. |
| `CommandToolkit.ps1` | The PowerShell code file that allows you to modify and insert your own commands, used by the batch launcher. ||
| `command_toolkit.py` | The Linux and macOS app |

## Usage

### Windows 11
1. Download the standalone executable `Command-Toolkit.exe`
2. If SmartScreen warns you, choose **More info > Run anyway**.
3. Download the PowerShell version `CommandToolkit.ps1` and `Launch-CommandToolkit.bat` into the same folder.
4. Double-click `Launch-CommandToolkit.bat`.
5. If SmartScreen warns you, choose **More info > Run anyway**.
   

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

Read each description before running a command. Some commands change your system (for example `netsh winsock reset`, `chkdsk /f /r`, or package updates). User input is validated and quoted before it is passed to the shell.

## License

MIT (add a `LICENSE` file from GitHub's license template to make this official).
