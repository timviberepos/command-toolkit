Add-Type -AssemblyName System.Windows.Forms, System.Drawing, Microsoft.VisualBasic
[System.Windows.Forms.Application]::EnableVisualStyles()

# ---------------------------------------------------------------
#  Windows Command Toolkit
#  Select a command, read what it does, press Run (or Enter / double-click).
# ---------------------------------------------------------------

$script:Items = New-Object System.Collections.Generic.List[object]

function Add-Cmd($Cat, $Name, $Cmd, $Desc, $Admin = $false, $Prompt = $null, $Default = '') {
    $script:Items.Add([pscustomobject]@{
        Num = 0; Cat = $Cat; Name = $Name; Cmd = $Cmd; Desc = $Desc
        Admin = $Admin; Prompt = $Prompt; Default = $Default
    })
}

# ---------------- NETWORK ----------------
Add-Cmd 'Network' 'Tracert' 'tracert {0}' 'Traces the route your traffic takes to a host, hop by hop, with latency per hop. Great for finding where a connection slows down or dies.' $false 'Enter a host name or IP to trace:' 'google.com'
Add-Cmd 'Network' 'Ping' 'ping {0}' 'Sends test packets to a host to check it is reachable and how long replies take (latency and packet loss).' $false 'Enter a host name or IP to ping:' '8.8.8.8'
Add-Cmd 'Network' 'Pathping' 'pathping {0}' 'Combines ping and tracert: shows each hop and packet loss per hop. Takes about 5 minutes to finish.' $false 'Enter a host name or IP:' 'google.com'
Add-Cmd 'Network' 'IPConfig (full details)' 'ipconfig /all' 'Shows complete IP configuration for every adapter: IP address, subnet, gateway, DNS servers, MAC address, DHCP lease.'
Add-Cmd 'Network' 'IPConfig - flush DNS' 'ipconfig /flushdns' 'Clears the DNS resolver cache. Fixes sites that fail to load because of stale or wrong DNS entries.'
Add-Cmd 'Network' 'IPConfig - release and renew' 'ipconfig /release; ipconfig /renew' 'Drops your current DHCP address and requests a new one from the router. Your connection will briefly disconnect.' $true
Add-Cmd 'Network' 'Nslookup' 'nslookup {0}' 'Queries DNS to translate a domain name into an IP address. Useful for diagnosing DNS problems.' $false 'Enter a domain name:' 'google.com'
Add-Cmd 'Network' 'Public IP (ISP address)' 'Invoke-RestMethod https://api.ipify.org' 'Shows the public IP address your ISP assigned to your connection, which is the address websites see.'
Add-Cmd 'Network' 'Netstat (connections + PIDs)' 'netstat -ano' 'Lists all active connections and listening ports with the process ID (PID) that owns each. Match PIDs in Tasklist.'
Add-Cmd 'Network' 'Netstat (with program names)' 'netstat -b' 'Like netstat, but shows the executable behind each connection. Needs administrator rights.' $true
Add-Cmd 'Network' 'Resolve-DnsName' 'Resolve-DnsName {0} | Format-Table -AutoSize' 'Modern PowerShell DNS lookup. Shows the record types for a domain (A, AAAA, MX, TXT, CNAME, NS). More detail than nslookup.' $false 'Enter a domain name:' 'apple.com'
Add-Cmd 'Network' 'ARP table' 'arp -a' 'Shows the IP-to-MAC address table of devices your PC has recently talked to on the local network.'
Add-Cmd 'Network' 'Route print' 'route print' 'Displays the routing table: how your PC decides where to send traffic.'
Add-Cmd 'Network' 'Test-NetConnection (port check)' 'Test-NetConnection {0} -Port 443' 'PowerShell test that checks whether a specific TCP port (443 here) on a host is open and reachable.' $false 'Enter a host name or IP (tests port 443):' 'google.com'
Add-Cmd 'Network' 'Network adapters' 'Get-NetAdapter | Format-Table -AutoSize' 'Lists all network adapters with status, link speed and MAC address.'
Add-Cmd 'Network' 'MAC addresses' 'getmac /v' 'Shows the MAC address of each network adapter.'
Add-Cmd 'Network' 'Saved Wi-Fi profiles' 'netsh wlan show profiles' 'Lists all Wi-Fi networks this PC has saved.'
Add-Cmd 'Network' 'Wi-Fi report' 'netsh wlan show wlanreport' 'Generates an HTML report of Wi-Fi connection history and errors for the last few days.' $true
Add-Cmd 'Network' 'Wi-Fi interface status' 'netsh wlan show interfaces' 'Shows your current Wi-Fi connection: network name (SSID), signal strength, channel, radio type, link speed and security.'
Add-Cmd 'Network' 'Winsock reset' 'netsh winsock reset' 'CAUTION: Resets the Windows network socket catalog. Fixes odd connectivity problems. Restart your PC afterwards.' $true
Add-Cmd 'Network' 'TCP/IP stack reset' 'netsh int ip reset' 'CAUTION: Resets TCP/IP settings to defaults. Use when other network fixes fail. Restart afterwards.' $true

# ---------------- DISK & REPAIR ----------------
Add-Cmd 'Disk & Repair' 'SFC - scan and repair' 'sfc /scannow' 'System File Checker: scans protected Windows files and repairs corrupted ones automatically. Takes 10-20 minutes.' $true
Add-Cmd 'Disk & Repair' 'SFC - verify only' 'sfc /verifyonly' 'Scans system files for corruption but does not repair anything.' $true
Add-Cmd 'Disk & Repair' 'DISM - check health' 'DISM /Online /Cleanup-Image /CheckHealth' 'Quick check whether the Windows image has been flagged as corrupted.' $true
Add-Cmd 'Disk & Repair' 'DISM - scan health' 'DISM /Online /Cleanup-Image /ScanHealth' 'Deeper scan of the Windows image for corruption. Takes several minutes.' $true
Add-Cmd 'Disk & Repair' 'DISM - restore health' 'DISM /Online /Cleanup-Image /RestoreHealth' 'Repairs the Windows image using Windows Update. Run this first if SFC cannot fix problems, then run SFC again.' $true
Add-Cmd 'Disk & Repair' 'CHKDSK - online scan (C:)' 'chkdsk C: /scan' 'Scans the C: drive for file system errors while Windows keeps running. No restart needed.' $true
Add-Cmd 'Disk & Repair' 'CHKDSK - fix + bad sectors (C:)' 'chkdsk C: /f /r' 'CAUTION: Fixes errors and recovers readable data from bad sectors. On C: it asks to run at next restart (answer Y). Can take hours.' $true
Add-Cmd 'Disk & Repair' 'Defrag / Optimize (C:)' 'defrag C: /O' 'Optimizes the drive: defragments HDDs, or sends TRIM to SSDs.' $true
Add-Cmd 'Disk & Repair' 'Disk health' 'Get-PhysicalDisk | Format-Table FriendlyName, MediaType, HealthStatus, OperationalStatus, Size -AutoSize' 'Shows each physical disk with its type (SSD/HDD) and health status.'
Add-Cmd 'Disk & Repair' 'Volumes and free space' 'Get-Volume | Format-Table -AutoSize' 'Lists all volumes with drive letter, file system, health and free space.'
Add-Cmd 'Disk & Repair' 'Disk Cleanup' 'cleanmgr' 'Opens the Disk Cleanup tool to remove temporary files, caches and old update files.'
Add-Cmd 'Disk & Repair' 'Memory diagnostic' 'mdsched.exe' 'Opens Windows Memory Diagnostic to test your RAM. It asks to restart and tests on boot.' $true
Add-Cmd 'Disk & Repair' 'BitLocker status' 'manage-bde -status' 'Shows the BitLocker encryption status of every drive: whether it is encrypted, the percentage done, and the protection state.' $true
Add-Cmd 'Disk & Repair' 'Disks (layout + health)' 'Get-Disk | Format-Table Number, FriendlyName, PartitionStyle, HealthStatus, OperationalStatus, @{n="SizeGB";e={[int]($_.Size/1GB)}} -AutoSize' 'Lists each physical disk with its partition style (GPT or MBR), health status and size.'
Add-Cmd 'Disk & Repair' 'Partitions' 'Get-Partition | Format-Table DiskNumber, PartitionNumber, DriveLetter, Type, @{n="SizeGB";e={[math]::Round($_.Size/1GB,1)}} -AutoSize' 'Lists every partition on every disk, including hidden ones like EFI and Recovery, with drive letter, type and size.'

# ---------------- SYSTEM ----------------
Add-Cmd 'System' 'System information' 'systeminfo' 'Shows OS version, install date, uptime, hardware summary, hotfixes and network cards.'
Add-Cmd 'System' 'Tasklist' 'tasklist' 'Lists all running processes with their PID and memory use.'
Add-Cmd 'System' 'Taskkill (by PID)' 'taskkill /PID {0} /F' 'Force-ends a process by its PID (get the PID from Tasklist or Netstat).' $false 'Enter the PID to kill:' ''
Add-Cmd 'System' 'Top 15 processes by CPU' 'Get-Process | Sort-Object CPU -Descending | Select-Object -First 15 Name, Id, CPU, @{n="MemMB";e={[int]($_.WorkingSet/1MB)}} | Format-Table -AutoSize' 'Shows the 15 processes that have used the most CPU time. Useful when the PC feels slow.'
Add-Cmd 'System' 'Top 15 processes by memory' 'Get-Process | Sort-Object WorkingSet -Descending | Select-Object -First 15 Name, Id, @{n="MemMB";e={[int]($_.WorkingSet/1MB)}} | Format-Table -AutoSize' 'Shows the 15 processes using the most RAM right now.'
Add-Cmd 'System' 'Whoami (full)' 'whoami /all' 'Shows the current user, groups and privileges.'
Add-Cmd 'System' 'Driver list' 'driverquery' 'Lists all installed device drivers.'
Add-Cmd 'System' 'Services' 'Get-Service | Sort-Object Status | Format-Table -AutoSize' 'Lists Windows services and whether they are running or stopped.'
Add-Cmd 'System' 'Installed updates' 'Get-HotFix | Sort-Object InstalledOn -Descending | Format-Table -AutoSize' 'Lists installed Windows updates, newest first.'
Add-Cmd 'System' 'Recent system errors' 'Get-WinEvent -FilterHashtable @{LogName="System";Level=2} -MaxEvents 30 | Format-Table TimeCreated, ProviderName, Message -Wrap' 'Shows the 30 most recent error events from the System log. Handy for troubleshooting crashes.'
Add-Cmd 'System' 'Scheduled tasks' 'schtasks /query /fo table' 'Lists all scheduled tasks on the PC.'
Add-Cmd 'System' 'Group Policy update' 'gpupdate /force' 'Re-applies Group Policy settings immediately.'
Add-Cmd 'System' 'Group Policy results' 'gpresult /r' 'Shows which Group Policies are applied to this user and computer.'
Add-Cmd 'System' 'Battery report' 'powercfg /batteryreport /output "$env:USERPROFILE\Desktop\battery-report.html"' 'Creates an HTML battery health report on your Desktop (laptops).'
Add-Cmd 'System' 'Sleep study report' 'powercfg /sleepstudy /output "$env:USERPROFILE\Desktop\sleepstudy-report.html"' 'Creates an HTML report on your Desktop showing what drained the battery during sleep. Works on laptops with Modern Standby.' $true
Add-Cmd 'System' 'Energy / power report' 'powercfg /energy /output "$env:USERPROFILE\Desktop\energy-report.html"' 'Monitors the system for 60 seconds, then saves a power-efficiency problem report to your Desktop.' $true
Add-Cmd 'System' 'Local user accounts' 'net user' 'Lists the local user accounts on this PC.'
Add-Cmd 'System' 'Local administrators' 'net localgroup administrators' 'Lists every account that has administrator rights on this PC. Useful for security checks.'
Add-Cmd 'System' 'Failed logon attempts' 'Get-WinEvent -FilterHashtable @{LogName="Security";Id=4625} -MaxEvents 20 -ErrorAction SilentlyContinue | Format-Table TimeCreated, Message -Wrap' 'Lists the last 20 failed sign-in attempts from the Security log. Good for spotting someone guessing passwords. Needs administrator rights.' $true
Add-Cmd 'System' 'Serial number (BIOS)' 'Get-CimInstance Win32_BIOS | Format-List Manufacturer, SerialNumber, SMBIOSBIOSVersion' 'Shows your PC serial number, the BIOS manufacturer and the BIOS version.'
Add-Cmd 'System' 'Motherboard serial' 'Get-CimInstance Win32_BaseBoard | Format-List Manufacturer, Product, SerialNumber' 'Shows the motherboard maker, model and serial. Useful for custom-built PCs where the BIOS serial is blank.'

for ($i = 0; $i -lt $script:Items.Count; $i++) { $script:Items[$i].Num = $i + 1 }

# ---------------- RUN LOGIC ----------------
function Run-Item($it, [bool]$ForceAdmin) {
    if (-not $it) { return }

    if ($it.Desc -like 'CAUTION*') {
        $r = [System.Windows.Forms.MessageBox]::Show("$($it.Desc)`n`nRun it anyway?", $it.Name, 'YesNo', 'Warning')
        if ($r -ne 'Yes') { return }
    }

    $cmd = $it.Cmd
    if ($it.Prompt) {
        $v = [Microsoft.VisualBasic.Interaction]::InputBox($it.Prompt, $it.Name, $it.Default)
        if ([string]::IsNullOrWhiteSpace($v)) { return }
        $v = $v.Trim()
        if ($v -notmatch '^[\w\.\-:/\\ ]+$') {
            [System.Windows.Forms.MessageBox]::Show('Invalid input. Use only letters, numbers, dots, dashes and colons.', 'Input rejected', 'OK', 'Error') | Out-Null
            return
        }
        $cmd = $cmd.Replace('{0}', $v)
    }

    $echo = $cmd.Replace("'", "''")
    $payload = "Write-Host '> $echo' -ForegroundColor Cyan; Write-Host ''; $cmd; Write-Host ''; Write-Host 'Finished. You can close this window.' -ForegroundColor Green"
    $enc = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($payload))

    $args2 = @('-NoProfile', '-NoExit', '-ExecutionPolicy', 'Bypass', '-EncodedCommand', $enc)
    try {
        if ($it.Admin -or $ForceAdmin) {
            Start-Process powershell.exe -ArgumentList $args2 -Verb RunAs
        } else {
            Start-Process powershell.exe -ArgumentList $args2
        }
    } catch {
        [System.Windows.Forms.MessageBox]::Show("Could not start the command.`n$($_.Exception.Message)", 'Error', 'OK', 'Error') | Out-Null
    }
}

# ---------------- UI ----------------
$font = New-Object System.Drawing.Font('Segoe UI', 10)
$form = New-Object System.Windows.Forms.Form
$form.Text = 'Windows Command Toolkit'
$form.Size = New-Object System.Drawing.Size(1020, 660)
$form.MinimumSize = New-Object System.Drawing.Size(900, 500)
$form.StartPosition = 'CenterScreen'
$form.Font = $font

$lblSearch = New-Object System.Windows.Forms.Label
$lblSearch.Text = 'Search:'; $lblSearch.Location = '12,16'; $lblSearch.AutoSize = $true
$txtSearch = New-Object System.Windows.Forms.TextBox
$txtSearch.Location = '72,12'; $txtSearch.Width = 280

$cmbCat = New-Object System.Windows.Forms.ComboBox
$cmbCat.Location = '365,12'; $cmbCat.Width = 190; $cmbCat.DropDownStyle = 'DropDownList'
[void]$cmbCat.Items.Add('All categories')
($script:Items | Select-Object -ExpandProperty Cat -Unique) | ForEach-Object { [void]$cmbCat.Items.Add($_) }
$cmbCat.SelectedIndex = 0

$lv = New-Object System.Windows.Forms.ListView
$lv.Location = '12,46'; $lv.Size = New-Object System.Drawing.Size(560, 565)
$lv.Anchor = 'Top,Bottom,Left'
$lv.View = 'Details'; $lv.FullRowSelect = $true; $lv.GridLines = $true
$lv.HideSelection = $false; $lv.MultiSelect = $false
[void]$lv.Columns.Add('#', 40)
[void]$lv.Columns.Add('Command', 250)
[void]$lv.Columns.Add('Category', 190)
[void]$lv.Columns.Add('Admin', 55)

$grp = New-Object System.Windows.Forms.GroupBox
$grp.Text = 'Details'; $grp.Location = '585,46'; $grp.Size = New-Object System.Drawing.Size(410, 565)
$grp.Anchor = 'Top,Bottom,Left,Right'

$lblName = New-Object System.Windows.Forms.Label
$lblName.Location = '12,26'; $lblName.Size = New-Object System.Drawing.Size(385, 30)
$lblName.Font = New-Object System.Drawing.Font('Segoe UI', 13, [System.Drawing.FontStyle]::Bold)
$lblName.Anchor = 'Top,Left,Right'

$txtDesc = New-Object System.Windows.Forms.TextBox
$txtDesc.Location = '12,62'; $txtDesc.Size = New-Object System.Drawing.Size(385, 170)
$txtDesc.Multiline = $true; $txtDesc.ReadOnly = $true; $txtDesc.BorderStyle = 'None'
$txtDesc.BackColor = $form.BackColor; $txtDesc.Anchor = 'Top,Left,Right'

$lblCmd = New-Object System.Windows.Forms.Label
$lblCmd.Text = 'Command that will run:'; $lblCmd.Location = '12,245'; $lblCmd.AutoSize = $true

$txtCmd = New-Object System.Windows.Forms.TextBox
$txtCmd.Location = '12,270'; $txtCmd.Size = New-Object System.Drawing.Size(385, 90)
$txtCmd.Multiline = $true; $txtCmd.ReadOnly = $true
$txtCmd.Font = New-Object System.Drawing.Font('Consolas', 10)
$txtCmd.Anchor = 'Top,Left,Right'

$lblAdmin = New-Object System.Windows.Forms.Label
$lblAdmin.Location = '12,370'; $lblAdmin.Size = New-Object System.Drawing.Size(385, 40)
$lblAdmin.ForeColor = [System.Drawing.Color]::DarkOrange

$btnRun = New-Object System.Windows.Forms.Button
$btnRun.Text = 'Run'; $btnRun.Location = '12,420'; $btnRun.Size = New-Object System.Drawing.Size(185, 44)
$btnRun.Font = New-Object System.Drawing.Font('Segoe UI', 11, [System.Drawing.FontStyle]::Bold)
$btnRun.Enabled = $false

$btnAdmin = New-Object System.Windows.Forms.Button
$btnAdmin.Text = 'Run as Administrator'; $btnAdmin.Location = '212,420'; $btnAdmin.Size = New-Object System.Drawing.Size(185, 44)
$btnAdmin.Enabled = $false

$lblHint = New-Object System.Windows.Forms.Label
$lblHint.Text = 'Tip: double-click a command or press Enter to run it.'
$lblHint.Location = '12,480'; $lblHint.Size = New-Object System.Drawing.Size(385, 40)
$lblHint.ForeColor = [System.Drawing.Color]::Gray

$grp.Controls.AddRange(@($lblName, $txtDesc, $lblCmd, $txtCmd, $lblAdmin, $btnRun, $btnAdmin, $lblHint))
$form.Controls.AddRange(@($lblSearch, $txtSearch, $cmbCat, $lv, $grp))

function Refresh-List {
    $q = $txtSearch.Text.Trim()
    $cat = $cmbCat.SelectedItem
    $lv.BeginUpdate()
    $lv.Items.Clear()
    foreach ($it in $script:Items) {
        if ($cat -ne 'All categories' -and $it.Cat -ne $cat) { continue }
        if ($q -and ("$($it.Name) $($it.Cmd) $($it.Desc)" -notlike "*$q*")) { continue }
        $li = New-Object System.Windows.Forms.ListViewItem([string]$it.Num)
        [void]$li.SubItems.Add($it.Name)
        [void]$li.SubItems.Add($it.Cat)
        [void]$li.SubItems.Add($(if ($it.Admin) { 'Yes' } else { '' }))
        $li.Tag = $it
        [void]$lv.Items.Add($li)
    }
    $lv.EndUpdate()
}

function Show-Details {
    if ($lv.SelectedItems.Count -eq 0) {
        $lblName.Text = ''; $txtDesc.Text = ''; $txtCmd.Text = ''; $lblAdmin.Text = ''
        $btnRun.Enabled = $false; $btnAdmin.Enabled = $false
        return
    }
    $it = $lv.SelectedItems[0].Tag
    $lblName.Text = "$($it.Num). $($it.Name)"
    $txtDesc.Text = $it.Desc
    $txtCmd.Text = $it.Cmd
    $lblAdmin.Text = $(if ($it.Admin) { 'Requires administrator rights (Windows will ask for permission).' } else { '' })
    $btnRun.Enabled = $true; $btnAdmin.Enabled = $true
}

$txtSearch.Add_TextChanged({ Refresh-List })
$cmbCat.Add_SelectedIndexChanged({ Refresh-List })
$lv.Add_SelectedIndexChanged({ Show-Details })
$lv.Add_ItemActivate({ if ($lv.SelectedItems.Count -gt 0) { Run-Item $lv.SelectedItems[0].Tag $false } })
$btnRun.Add_Click({ if ($lv.SelectedItems.Count -gt 0) { Run-Item $lv.SelectedItems[0].Tag $false } })
$btnAdmin.Add_Click({ if ($lv.SelectedItems.Count -gt 0) { Run-Item $lv.SelectedItems[0].Tag $true } })

Refresh-List
if ($lv.Items.Count -gt 0) { $lv.Items[0].Selected = $true }
[void]$form.ShowDialog()
