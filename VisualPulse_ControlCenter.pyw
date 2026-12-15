import os
import sys
import time
import socket
import urllib.request
import subprocess
import threading
import webbrowser
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# Enable High DPI on Windows if available
try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
APP_SCRIPT = os.path.join(PROJECT_DIR, "app.py")
PORT = 5000
SERVER_URL = f"http://127.0.0.1:{PORT}"
STARTUP_FOLDER = os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup")
STARTUP_SHORTCUT_VBS = os.path.join(STARTUP_FOLDER, "VisualPulse_AutoStart.vbs")

class VisualPulseControlCenter:
    def __init__(self, root):
        self.root = root
        self.root.title("VisualPulse AI - Standalone Control Center")
        self.root.geometry("760x650")
        self.root.minsize(700, 580)
        self.root.configure(bg="#0f172a")  # Slate 900
        
        self.server_process = None
        self.log_thread = None
        self.is_monitoring = True
        
        self._setup_styles()
        self._build_ui()
        self._start_status_monitor()

    def _setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('default')
        
        # Color palette
        self.colors = {
            "bg": "#0f172a",
            "card_bg": "#1e293b",
            "border": "#334155",
            "accent": "#0ea5e9",
            "accent_hover": "#0284c7",
            "success": "#10b981",
            "success_hover": "#059669",
            "danger": "#ef4444",
            "danger_hover": "#dc2626",
            "text": "#f8fafc",
            "text_muted": "#94a3b8",
            "log_bg": "#020617"
        }
        
    def _build_ui(self):
        # Top Header Bar
        header = tk.Frame(self.root, bg="#1e293b", height=70, bd=0, highlightthickness=1, highlightbackground="#334155")
        header.pack(fill="x", side="top")
        
        title_label = tk.Label(
            header,
            text="⚡ VISUALPULSE AI",
            font=("Segoe UI", 16, "bold"),
            fg="#0ea5e9",
            bg="#1e293b"
        )
        title_label.pack(side="left", padx=20, pady=(12, 2))
        
        subtitle_label = tk.Label(
            header,
            text="Standalone Enterprise AI Platform Manager",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#1e293b"
        )
        subtitle_label.pack(side="left", padx=(0, 20), pady=(16, 2))
        
        # Main Container
        main_frame = tk.Frame(self.root, bg="#0f172a")
        main_frame.pack(fill="both", expand=True, padx=20, pady=15)
        
        # Status Card
        status_card = tk.Frame(main_frame, bg="#1e293b", bd=0, highlightthickness=1, highlightbackground="#334155", padx=20, pady=15)
        status_card.pack(fill="x", pady=(0, 15))
        
        status_header_frame = tk.Frame(status_card, bg="#1e293b")
        status_header_frame.pack(fill="x")
        
        tk.Label(
            status_header_frame,
            text="SERVER STATUS",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#1e293b"
        ).pack(side="left")
        
        self.status_indicator = tk.Label(
            status_header_frame,
            text="● STOPPED",
            font=("Segoe UI", 11, "bold"),
            fg="#ef4444",
            bg="#1e293b"
        )
        self.status_indicator.pack(side="right")
        
        self.status_details = tk.Label(
            status_card,
            text=f"Endpoint: {SERVER_URL}  |  Port: {PORT}  |  Engine: Disconnected",
            font=("Consolas", 9),
            fg="#94a3b8",
            bg="#1e293b"
        )
        self.status_details.pack(anchor="w", pady=(8, 0))

        # Control Action Buttons Card
        actions_card = tk.Frame(main_frame, bg="#1e293b", bd=0, highlightthickness=1, highlightbackground="#334155", padx=20, pady=15)
        actions_card.pack(fill="x", pady=(0, 15))

        btn_frame = tk.Frame(actions_card, bg="#1e293b")
        btn_frame.pack(fill="x")

        # Custom styled buttons
        self.btn_start = tk.Button(
            btn_frame,
            text="▶ Start Server",
            font=("Segoe UI", 10, "bold"),
            fg="#ffffff",
            bg="#10b981",
            activebackground="#059669",
            activeforeground="#ffffff",
            bd=0,
            padx=18,
            pady=8,
            cursor="hand2",
            command=self.start_server
        )
        self.btn_start.pack(side="left", padx=(0, 10))

        self.btn_stop = tk.Button(
            btn_frame,
            text="⏹ Stop Server",
            font=("Segoe UI", 10, "bold"),
            fg="#ffffff",
            bg="#ef4444",
            activebackground="#dc2626",
            activeforeground="#ffffff",
            bd=0,
            padx=18,
            pady=8,
            cursor="hand2",
            state="disabled",
            command=self.stop_server
        )
        self.btn_stop.pack(side="left", padx=(0, 10))

        self.btn_open = tk.Button(
            btn_frame,
            text="🌐 Open Web App",
            font=("Segoe UI", 10, "bold"),
            fg="#ffffff",
            bg="#0ea5e9",
            activebackground="#0284c7",
            activeforeground="#ffffff",
            bd=0,
            padx=18,
            pady=8,
            cursor="hand2",
            command=self.open_browser
        )
        self.btn_open.pack(side="left", padx=(0, 10))

        self.btn_restart = tk.Button(
            btn_frame,
            text="🔄 Restart",
            font=("Segoe UI", 9),
            fg="#f8fafc",
            bg="#334155",
            activebackground="#475569",
            activeforeground="#ffffff",
            bd=0,
            padx=14,
            pady=8,
            cursor="hand2",
            command=self.restart_server
        )
        self.btn_restart.pack(side="left")

        # Settings & Options Bar
        settings_frame = tk.Frame(actions_card, bg="#1e293b")
        settings_frame.pack(fill="x", pady=(12, 0))

        self.autostart_var = tk.BooleanVar(value=os.path.exists(STARTUP_SHORTCUT_VBS))
        self.autostart_cb = tk.Checkbutton(
            settings_frame,
            text="Run VisualPulse AI automatically when Windows starts",
            variable=self.autostart_var,
            font=("Segoe UI", 9),
            fg="#f8fafc",
            bg="#1e293b",
            activebackground="#1e293b",
            activeforeground="#0ea5e9",
            selectcolor="#0f172a",
            command=self.toggle_autostart
        )
        self.autostart_cb.pack(side="left")

        # Live Console Output Header & Logs
        log_header = tk.Frame(main_frame, bg="#0f172a")
        log_header.pack(fill="x", pady=(5, 5))

        tk.Label(
            log_header,
            text="LIVE SERVER LOGS",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#0f172a"
        ).pack(side="left")

        tk.Button(
            log_header,
            text="Clear Console",
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#1e293b",
            activebackground="#334155",
            activeforeground="#ffffff",
            bd=0,
            padx=8,
            pady=2,
            cursor="hand2",
            command=self.clear_logs
        ).pack(side="right")

        # Log Text Box
        self.log_box = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            font=("Consolas", 9),
            bg="#020617",
            fg="#38bdf8",
            insertbackground="#ffffff",
            bd=1,
            relief="solid",
            highlightthickness=1,
            highlightbackground="#334155"
        )
        self.log_box.pack(fill="both", expand=True)
        self.log_box.tag_config("stderr", foreground="#f87171")
        self.log_box.tag_config("system", foreground="#a7f3d0")

        self._log_system("VisualPulse Control Center Initialized. Ready to launch anytime without Antigravity.\n")

    def _log_system(self, msg):
        self.log_box.insert(tk.END, f"[SYSTEM] {msg}\n", "system")
        self.log_box.see(tk.END)

    def _check_port_active(self, host="127.0.0.1", port=PORT):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        try:
            s.connect((host, port))
            s.close()
            return True
        except Exception:
            return False

    def _start_status_monitor(self):
        def monitor():
            while self.is_monitoring:
                is_running = self._check_port_active()
                self.root.after(0, self._update_status_ui, is_running)
                time.sleep(2)
                
        t = threading.Thread(target=monitor, daemon=True)
        t.start()

    def _update_status_ui(self, is_running):
        if is_running:
            self.status_indicator.config(text="● ONLINE", fg="#10b981")
            self.status_details.config(text=f"Endpoint: {SERVER_URL}  |  Port: {PORT}  |  Status: Healthy & Active")
            self.btn_start.config(state="disabled")
            self.btn_stop.config(state="normal")
        else:
            self.status_indicator.config(text="● OFFLINE", fg="#ef4444")
            self.status_details.config(text=f"Endpoint: {SERVER_URL}  |  Port: {PORT}  |  Status: Server Stopped")
            self.btn_start.config(state="normal")
            self.btn_stop.config(state="disabled")

    def start_server(self):
        if self._check_port_active():
            self._log_system("Server is already running!")
            return

        self._log_system("Launching app.py server process...")
        python_exe = sys.executable
        
        try:
            self.server_process = subprocess.Popen(
                [python_exe, APP_SCRIPT],
                cwd=PROJECT_DIR,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
            )
            
            # Start thread to read stdout/stderr
            def read_output():
                for line in iter(self.server_process.stdout.readline, ''):
                    if not line:
                        break
                    self.root.after(0, self._append_log, line)
                self.server_process.stdout.close()

            t = threading.Thread(target=read_output, daemon=True)
            t.start()
            
            self._log_system("Process started successfully. Waiting for HTTP response...")
            
            # Auto open browser after brief delay
            threading.Thread(target=self._auto_open_browser_thread, daemon=True).start()

        except Exception as e:
            self._log_system(f"Error starting server: {e}")
            messagebox.showerror("Error", f"Failed to start server:\n{e}")

    def _auto_open_browser_thread(self):
        for _ in range(15):
            time.sleep(0.5)
            if self._check_port_active():
                time.sleep(0.5)
                self.open_browser()
                break

    def _append_log(self, text):
        self.log_box.insert(tk.END, text)
        self.log_box.see(tk.END)

    def stop_server(self):
        self._log_system("Stopping VisualPulse AI server process...")
        if self.server_process and self.server_process.poll() is None:
            self.server_process.terminate()
            try:
                self.server_process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                self.server_process.kill()
            self.server_process = None
            self._log_system("Process terminated cleanly.")
        else:
            # Fallback: kill any python process running on port 5000 on Windows
            try:
                cmd = f"for /f \"tokens=5\" %a in ('netstat -aon ^| findstr :{PORT}') do taskkill /f /pid %a"
                subprocess.run(cmd, shell=True, capture_output=True)
                self._log_system("Killed process occupying port 5000.")
            except Exception as e:
                self._log_system(f"Failed to kill port process: {e}")

    def restart_server(self):
        self.stop_server()
        time.sleep(1)
        self.start_server()

    def open_browser(self):
        if not self._check_port_active():
            # Prompt user to start server
            if messagebox.askyesno("Server Offline", "The server is currently offline. Would you like to start it now?"):
                self.start_server()
                return
        webbrowser.open(SERVER_URL)

    def clear_logs(self):
        self.log_box.delete("1.0", tk.END)

    def toggle_autostart(self):
        enabled = self.autostart_var.get()
        if enabled:
            try:
                vbs_content = f'''Set WshShell = CreateObject("WScript.Shell")
WshShell.Run """{sys.executable}""" & " """{os.path.join(PROJECT_DIR, "VisualPulse_Silent_Launcher.vbs")}""", 0, False
'''
                # Alternatively run python app.py silently
                silent_vbs = os.path.join(PROJECT_DIR, "VisualPulse_Silent_Launcher.vbs")
                with open(STARTUP_SHORTCUT_VBS, "w", encoding="utf-8") as f:
                    f.write(f'Set WshShell = CreateObject("WScript.Shell")\n')
                    f.write(f'WshShell.Run "wscript.exe """{silent_vbs}"""", 0, False\n')
                self._log_system(f"Auto-start enabled! Shortcut added to Windows Startup folder.")
            except Exception as e:
                self._log_system(f"Failed to enable auto-start: {e}")
                self.autostart_var.set(False)
        else:
            try:
                if os.path.exists(STARTUP_SHORTCUT_VBS):
                    os.remove(STARTUP_SHORTCUT_VBS)
                self._log_system("Auto-start disabled. Removed shortcut from Windows Startup folder.")
            except Exception as e:
                self._log_system(f"Failed to remove auto-start: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = VisualPulseControlCenter(root)
    root.mainloop()
