import os
import sys
import subprocess

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

def install_all():
    pyw_exe = sys.executable.replace('python.exe', 'pythonw.exe')
    control_script = os.path.join(PROJECT_DIR, 'VisualPulse_ControlCenter.pyw')
    vbs_launcher = os.path.join(PROJECT_DIR, 'VisualPulse_Silent_Launcher.vbs')

    ps_script = f"""
$desktop = [Environment]::GetFolderPath("Desktop")

# 1. Control Center Shortcut
$s1 = (New-Object -ComObject WScript.Shell).CreateShortcut("$desktop\\VisualPulse AI Control Center.lnk")
$s1.TargetPath = "{pyw_exe}"
$s1.Arguments = '"{control_script}"'
$s1.WorkingDirectory = "{PROJECT_DIR}"
$s1.Description = "VisualPulse AI - Standalone Control Center"
$s1.IconLocation = "shell32.dll, 14"
$s1.Save()

# 2. Silent Launcher Shortcut
$s2 = (New-Object -ComObject WScript.Shell).CreateShortcut("$desktop\\VisualPulse AI (Silent Start).lnk")
$s2.TargetPath = "wscript.exe"
$s2.Arguments = '"{vbs_launcher}"'
$s2.WorkingDirectory = "{PROJECT_DIR}"
$s2.Description = "Start VisualPulse AI Server Silently"
$s2.IconLocation = "shell32.dll, 220"
$s2.Save()

Write-Host "SUCCESS"
"""

    res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], capture_output=True, text=True)
    print("PowerShell Output:", res.stdout)
    if res.stderr:
        print("PowerShell Error:", res.stderr)

if __name__ == "__main__":
    install_all()
