' VisualPulse AI - Silent Background Launcher
' Runs app.py silently in the background without any command prompt window showing up.

Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' Get project directory
scriptPath = WScript.ScriptFullName
projectDir = fso.GetParentFolderName(scriptPath)

' Run python app.py silently (0 = hide window, False = don't wait for completion)
WshShell.CurrentDirectory = projectDir
WshShell.Run "python app.py", 0, False

' Wait 2 seconds and open browser to localhost:5000
WScript.Sleep 2500
WshShell.Run "http://127.0.0.1:5000"
