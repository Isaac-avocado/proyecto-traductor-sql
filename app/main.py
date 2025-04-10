import sys
import os

# Añadir el directorio raíz del proyecto al sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import tkinter as tk
from view import LexerApp

if __name__ == "__main__":
    root = tk.Tk()
    app = LexerApp(root)
    root.mainloop()
