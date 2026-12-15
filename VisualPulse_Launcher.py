import os
import sys

# Launcher entrypoint for VisualPulse AI Control Center
control_center_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "VisualPulse_ControlCenter.pyw")
with open(control_center_path, "r", encoding="utf-8") as f:
    code = compile(f.read(), control_center_path, 'exec')
    exec(code)
