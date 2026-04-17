import customtkinter as ctk
from tkinter import filedialog, messagebox
import re

# Nastavenia moderného vzhľadu
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("FIVEM TRIGGER HUNTER v2.0 - Made by Matykke")
        self.geometry("700x650")
        self.configure(fg_color="#050505") # Ešte temnejšie pozadie

        # --- LOGIN SCREEN ---
        self.login_frame = ctk.CTkFrame(self, corner_radius=20, fg_color="#0d0d0d", border_width=1, border_color="#2ecc71")
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.6, relheight=0.5)

        self.label = ctk.CTkLabel(self.login_frame, text="SYSTEM ACCESS", font=("Segoe UI", 26, "bold"), text_color="#2ecc71")
        self.label.pack(pady=(40, 5))
        
        self.dev_label = ctk.CTkLabel(self.login_frame, text="Software by Matykke", font=("Segoe UI", 10), text_color="#555")
        self.dev_label.pack(pady=(0, 20))

        self.entry = ctk.CTkEntry(self.login_frame, placeholder_text="Enter License Key...", show="*", width=280, height=45, border_color="#2ecc71", fg_color="#151515")
        self.entry.pack(pady=10)

        self.btn_login = ctk.CTkButton(self.login_frame, text="INITIALIZE", command=self.check_login, 
                                      font=("Segoe UI", 14, "bold"), fg_color="#2ecc71", hover_color="#27ae60", text_color="black", height=45)
        self.btn_login.pack(pady=30)

    def check_login(self):
        if self.entry.get() == "admin": 
            self.login_frame.destroy()
            self.show_main_app()
        else:
            messagebox.showerror("Access Denied", "Invalid Security Key!")

    def show_main_app(self):
        # Hlavný kontajner
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(expand=True, fill="both", padx=30, pady=30)

        # Header s tvojím menom
        self.header = ctk.CTkLabel(self.main_container, text="TRIGGER HUNTER", font=("Segoe UI", 32, "bold"), text_color="#2ecc71")
        self.header.pack(pady=(0, 5))
        
        self.sub_header = ctk.CTkLabel(self.main_container, text="MADE BY MATYKKE | ADVANCED ANALYZER", font=("Segoe UI", 11, "bold"), text_color="#333")
        self.sub_header.pack(pady=(0, 20))

        # Horný panel s tlačidlami
        self.top_panel = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.top_panel.pack(fill="x", pady=10)

        self.btn_browse = ctk.CTkButton(self.top_panel, text="SELECT DUMP", command=self.load_file, 
                                       fg_color="#111", border_width=1, border_color="#2ecc71", hover_color="#1a1a1a")
        self.btn_browse.pack(side="left", padx=5, expand=True, fill="x")

        self.btn_scan = ctk.CTkButton(self.top_panel, text="RUN SCANNER", command=self.start_scan, state="disabled",
                                     fg_color="#2ecc71", text_color="black", font=("Segoe UI", 13, "bold"), hover_color="#27ae60")
        self.btn_scan.pack(side="left", padx=5, expand=True, fill="x")

        # Status Label
        self.file_label = ctk.CTkLabel(self.main_container, text="Waiting for input...", text_color="#444", font=("Consolas", 11))
        self.file_label.pack(pady=5)

        # Výsledky (Text area)
        self.results_box = ctk.CTkTextbox(self.main_container, corner_radius=15, border_width=1, border_color="#222", 
                                        fg_color="#080808", text_color="#2ecc71", font=("Consolas", 12))
        self.results_box.pack(expand=True, fill="both", pady=(10, 20))

        # Footer Copyright
        self.footer = ctk.CTkLabel(self.main_container, text="© 2024 Matykke. All rights reserved.", font=("Segoe UI", 10), text_color="#222")
        self.footer.pack(side="bottom")

        self.selected_file = ""

    def load_file(self):
        self.selected_file = filedialog.askopenfilename(filetypes=[("FiveM Dumps", "*.lua;*.txt"), ("All files", "*.*")])
        if self.selected_file:
            name = self.selected_file.split("/")[-1]
            self.file_label.configure(text=f"TARGET: {name}", text_color="#2ecc71")
            self.btn_scan.configure(state="normal")

    def start_scan(self):
        self.results_box.delete("1.0", "end")
        self.results_box.insert("end", ">>> SYSTEM BY MATYKKE INITIALIZED...\n")
        self.results_box.insert("end", ">>> SCANNING CORE FILES...\n" + "="*40 + "\n")
        
        patterns = [
            r"TriggerServerEvent\(['\"]([^'\"]*money[^'\"]*)['\"]",
            r"TriggerServerEvent\(['\"]([^'\"]*pay[^'\"]*)['\"]",
            r"TriggerServerEvent\(['\"]([^'\"]*salary[^'\"]*)['\"]",
            r"TriggerServerEvent\(['\"]([^'\"]*reward[^'\"]*)['\"]",
            r"TriggerServerEvent\(['\"]([^'\"]*bank[^'\"]*)['\"]",
            r"addMoney",
            r"giveAccountMoney"
        ]

        found_count = 0
        try:
            with open(self.selected_file, "r", encoding="utf-8", errors="ignore") as f:
                content = f.readlines()
                for i, line in enumerate(content):
                    for p in patterns:
                        matches = re.findall(p, line, re.IGNORECASE)
                        if matches:
                            for match in matches:
                                self.results_box.insert("end", f"[!] VULNERABILITY: {match}\n[L] LINE: {i+1}\n\n")
                                found_count += 1
            
            if found_count == 0:
                self.results_box.insert("end", ">>> NO TRIGGERS FOUND.")
            else:
                self.results_box.insert("end", "="*40 + f"\n>>> ANALYSIS COMPLETE. {found_count} VULNERABILITIES.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed: {e}")

if __name__ == "__main__":
    app = App()
    app.mainloop()