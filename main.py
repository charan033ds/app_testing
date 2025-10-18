import customtkinter as ctk
from src.ui.app_window import AutoUploaderApp

def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    app = AutoUploaderApp()
    app.mainloop()

if __name__ == "__main__":
    main()
