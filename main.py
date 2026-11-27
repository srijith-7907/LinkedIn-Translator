"""
Application Entry Point for LinkedIn Translator.
Initializes the CustomTkinter runtime, instantiates the main application
window controller, and launches the graphical user interface event loop.
"""

import sys
import tkinter as tk
from gui import LinkedInTranslatorGUI


def main():
    """
    Main function to bootstrap and run the LinkedIn Translator application.
    Enforces clean exception handling and diagnostic reporting for beginners.
    """
    try:
        # Instantiate and run main CustomTkinter application window
        app = LinkedInTranslatorGUI()
        app.mainloop()
    except KeyboardInterrupt:
        print("\n[Info] Application closed by user interrupt.")
        sys.exit(0)
    except Exception as exc:
        print(f"\n[Fatal Error] Could not start application: {exc}")
        # Optional: Attempt to show a native Tkinter error popup if GUI engine failed
        try:
            from tkinter import messagebox
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("LinkedIn Translator - Error", f"An unexpected error occurred:\n\n{exc}")
            root.destroy()
        except Exception:
            pass
        sys.exit(1)


if __name__ == "__main__":
    main()

