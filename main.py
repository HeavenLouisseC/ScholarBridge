#!/usr/bin/env python3
import os
import sys

# Auto-detect and switch to local project virtualenv if running outside it
_LOCAL_VENV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "env", "bin", "python")
if os.path.exists(_LOCAL_VENV) and os.path.abspath(sys.executable) != os.path.abspath(_LOCAL_VENV):
    try:
        import kivy  # Check if global environment already has kivy
    except ImportError:
        import subprocess
        sys.exit(subprocess.call([_LOCAL_VENV] + sys.argv))

from kivy.app import App
from kivy.core.window import Window
from kivy.properties import NumericProperty
from kivy.utils import platform
from core.main_interface import Interface

# -------------------------------
# APP: Window Configuration
# -------------------------------

#uncomment if your running on mobile
#Window.size = 360, 702

class ScholarBridge(App):
    unread_count = NumericProperty(0)
    
    def build(self):
        return Interface()

if platform == 'android':
    from android.permissions import request_permissions, Permission
    request_permissions([Permission.WRITE_EXTERNAL_STORAGE])

if __name__ == "__main__":
    ScholarBridge().run()
