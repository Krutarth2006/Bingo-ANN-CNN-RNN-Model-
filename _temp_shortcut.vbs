
Set WshShell = CreateObject("WScript.Shell")
Set oLink = WshShell.CreateShortcut("C:\Users\saadp\Desktop\VisualPulse AI Control Center.lnk")
oLink.TargetPath = "C:\Users\saadp\AppData\Local\Programs\Python\Python310\pythonw.exe"
oLink.Arguments = ""G:\Bingo\VisualPulse_ControlCenter.pyw""
oLink.WorkingDirectory = "G:\Bingo"
oLink.Description = "VisualPulse AI - Standalone Control Center"
oLink.IconLocation = "shell32.dll, 14"
oLink.Save
