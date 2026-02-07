"""
Auto Face Capture Application

Main entry point for the application.
"""

import tkinter as tk
from ui import FaceCaptureUI

if __name__ == "__main__":
    root = tk.Tk()
    app = FaceCaptureUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()
