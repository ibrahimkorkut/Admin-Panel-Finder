import requests
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import customtkinter as ctk
from tkinter import messagebox

# Color Palette from User Image
COLOR_DARK = "#135D77"      # Top dark teal
COLOR_MEDIUM = "#0B8394"    # Mid teal
COLOR_LIGHT = "#80B1B6"     # Light teal/mint
COLOR_OFF_WHITE = "#E8F2F6" # Lightest blue/white

# Common paths for admin panels
ADMIN_PATHS = [
    "admin/", "administrator/", "admin1/", "admin2/", "admin3/", "admin4/", "admin5/",
    "usuarios/", "usuario/", "moderator/", "webadmin/", "adminarea/", "bb-admin/",
    "adminLogin/", "admin_area/", "panel-administracion/", "instadmin/",
    "memberadmin/", "administratorlogin/", "adm/", "admin/cp.php", "cp.php",
    "administrator/index.php", "administrator/login.php", "webadmin/login.php",
    "admin/admin_login.php", "admin_login.php", "administrator/account.php",
    "admin_area/admin.php", "pages/admin/admin-login.php", "admin/admin-login.php",
    "admin-login.php", "bb-admin/index.php", "bb-admin/login.php", "bb-admin/admin.php",
    "admin/home.php", "admin_area/login.php", "admin_area/index.php",
    "admin/controlpanel.php", "admin.php", "admincp/index.asp", "admincp/login.asp",
    "admincp/index.html", "admin/account.html", "adminpanel.html", "webadmin.html",
    "webadmin/index.html", "webadmin/login.html", "admin/admin_login.html", "admin_login.html",
    "panel-administracion/login.html", "admin/controlpanel.html", "admin.html", "admin/cp.html",
    "cp.html", "administrator/index.html", "administrator/login.html", "administrator/account.html",
    "administrator.html", "login.html", "modelsearch/login.html", "moderator.html",
    "moderator/login.html", "moderator/admin.html", "account.html", "controlpanel.html",
    "admincontrol.html", "admin_login.html", "panel-administracion/login.php", "wp-login.php",
    "wp-admin/", "login.php", "user.php", "cpanel/", "cpanel.php", "cp/", "login/"
]

class AdminFinderModern(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("CyberScan v4.0 - Admin Panel Finder")
        self.geometry("900x700")
        self.configure(fg_color=COLOR_DARK)
        
        # Appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # Header Section
        self.header = ctk.CTkFrame(self, height=100, fg_color=COLOR_MEDIUM, corner_radius=0)
        self.header.grid(row=0, column=0, sticky="ew")
        
        self.title_label = ctk.CTkLabel(
            self.header, text="ADMIN PANEL FINDER", 
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=COLOR_OFF_WHITE
        )
        self.title_label.pack(pady=(20, 5))
        
        self.subtitle_label = ctk.CTkLabel(
            self.header, text="Academic Cyber Security Research Tool", 
            font=ctk.CTkFont(size=14),
            text_color=COLOR_LIGHT
        )
        self.subtitle_label.pack(pady=(0, 20))

        # Control Section
        self.controls = ctk.CTkFrame(self, fg_color="transparent")
        self.controls.grid(row=1, column=0, sticky="ew", padx=40, pady=30)
        self.controls.grid_columnconfigure(0, weight=1)

        self.url_entry = ctk.CTkEntry(
            self.controls, placeholder_text="Target Site (e.g., example.com)", 
            height=50, corner_radius=25, 
            fg_color=COLOR_OFF_WHITE, text_color=COLOR_DARK,
            placeholder_text_color="gray",
            font=ctk.CTkFont(size=16)
        )
        self.url_entry.grid(row=0, column=0, sticky="ew", padx=(0, 20))
        self.url_entry.insert(0, "example.com")

        self.scan_btn = ctk.CTkButton(
            self.controls, text="INITIALIZE SCAN", 
            command=self.start_scan, 
            height=50, width=200, corner_radius=25,
            fg_color=COLOR_MEDIUM, hover_color=COLOR_LIGHT,
            font=ctk.CTkFont(size=16, weight="bold"),
            border_width=2, border_color=COLOR_LIGHT
        )
        self.scan_btn.grid(row=0, column=1)

        # Output Section
        self.output_frame = ctk.CTkFrame(self, fg_color="#0a1a1f", corner_radius=15, border_width=1, border_color=COLOR_MEDIUM)
        self.output_frame.grid(row=2, column=0, sticky="nsew", padx=40, pady=(0, 20))
        
        self.textbox = ctk.CTkTextbox(
            self.output_frame, fg_color="transparent", 
            text_color="#00ff41", font=ctk.CTkFont(family="Consolas", size=13),
            scrollbar_button_color=COLOR_MEDIUM,
            scrollbar_button_hover_color=COLOR_LIGHT
        )
        self.textbox.pack(expand=True, fill="both", padx=10, pady=10)

        # Progress Section
        self.progress_bar = ctk.CTkProgressBar(self, height=8, fg_color="#0a1a1f", progress_color=COLOR_MEDIUM)
        self.progress_bar.grid(row=3, column=0, sticky="ew", padx=40, pady=(0, 10))
        self.progress_bar.set(0)

        # Footer
        self.footer = ctk.CTkLabel(self, text="Status: Ready for Operation", font=ctk.CTkFont(size=12), text_color=COLOR_LIGHT)
        self.footer.grid(row=4, column=0, pady=(0, 10))

        self.is_scanning = False

    def log(self, text, type="info"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        prefix = "[*]"
        if type == "success": prefix = "[+]"
        elif type == "error": prefix = "[-]"
        elif type == "redirect": prefix = "[!]"
        
        self.textbox.insert("end", f"{timestamp} {prefix} {text}\n")
        self.textbox.see("end")

    def start_scan(self):
        if self.is_scanning:
            return
            
        target = self.url_entry.get().strip()
        if not target:
            messagebox.showwarning("Warning", "Please enter a valid target domain.")
            return

        self.is_scanning = True
        self.scan_btn.configure(state="disabled", text="SCANNING...")
        self.textbox.delete("1.0", "end")
        self.footer.configure(text=f"Status: Scanning {target}...")
        self.progress_bar.set(0)
        
        self.log(f"Initializing probe on host: {target}")
        
        # Start in thread to keep UI alive
        threading.Thread(target=self.run_engine, args=(target,), daemon=True).start()

    def run_engine(self, target):
        if not target.startswith("http"):
            base_urls = [f"https://{target}", f"http://{target}"]
        else:
            base_urls = [target]

        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/121.0.0.0'}
        
        # Calculate actual total tasks based on number of base URLs
        total_tasks = len(ADMIN_PATHS) * len(base_urls)
        completed = 0
        found_count = 0

        for base_url in base_urls:
            base_url = base_url.rstrip("/")
            try:
                # Initial handshake
                requests.get(base_url, timeout=5, headers=headers)
            except:
                completed += len(ADMIN_PATHS)
                self.progress_bar.set(completed / total_tasks)
                continue

            with ThreadPoolExecutor(max_workers=15) as executor:
                futures = {executor.submit(self.probe_path, base_url, path, headers): path for path in ADMIN_PATHS}
                for f in futures:
                    res = f.result()
                    if res:
                        found_count += 1
                    completed += 1
                    self.progress_bar.set(completed / total_tasks)

        # Force bar to 100% just in case of any rounding issues
        self.progress_bar.set(1.0)
        self.is_scanning = False
        self.after(0, lambda: self.scan_btn.configure(state="normal", text="INITIALIZE SCAN"))
        self.after(0, lambda: self.footer.configure(text="Status: Scan Complete"))
        
        if found_count > 0:
            self.after(0, lambda: messagebox.showinfo("Success", f"Operation Complete. Found {found_count} potential panels."))
        else:
            self.log("No common panels identified.")
            self.after(0, lambda: messagebox.showinfo("Finished", "Scan complete. No results found."))

    def probe_path(self, base_url, path, headers):
        url = f"{base_url}/{path}"
        try:
            response = requests.get(url, timeout=7, headers=headers, allow_redirects=False)
            status = response.status_code
            if status == 200:
                self.after(0, lambda u=url: self.log(f"FOUND: {u}", "success"))
                return True
            elif status in [301, 302]:
                self.after(0, lambda u=url: self.log(f"REDIRECT: {u}", "redirect"))
                return True
        except:
            pass
        return False

if __name__ == "__main__":
    app = AdminFinderModern()
    app.mainloop()
