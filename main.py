# ==========================================
# Project   : SecurePass Pro
# Developer : Vishal Rakhonde
# Company   : Auspify Technologies
# ==========================================

import tkinter as tk
import sys

from pathlib import Path
from gui import SecurePassApp


def main():

    root = tk.Tk()

    base_path = Path(
        getattr(
            sys,
            "_MEIPASS",
            Path(__file__).resolve().parent
        )
    )

    icon_path = base_path / "assets" / "icons" / "securepass.ico"

    if icon_path.exists():
        root.iconbitmap(str(icon_path))

    app = SecurePassApp(root)

    root.mainloop()


if __name__ == "__main__":

    main()