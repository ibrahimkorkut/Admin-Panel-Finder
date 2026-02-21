import requests
import sys

# Common paths for admin panels
ADMIN_PATHS = [
    "admin/", "administrator/", "admin1/", "admin2/", "admin3/", "admin4/", "admin5/",
    "usuarios/", "usuario/", "administrator/", "moderator/", "webadmin/", "adminarea/",
    "bb-admin/", "adminLogin/", "admin_area/", "panel-administracion/", "instadmin/",
    "memberadmin/", "administratorlogin/", "adm/", "admin/cp.php", "cp.php", "administrator/index.php",
    "administrator/login.php", "nsw/admin/login.php", "webadmin/login.php", "admin/admin_login.php",
    "admin_login.php", "administrator/account.php", "admin_area/admin.php", "pages/admin/admin-login.php",
    "admin/admin-login.php", "admin-login.php", "bb-admin/index.php", "bb-admin/login.php",
    "bb-admin/admin.php", "admin/home.php", "admin_area/login.php", "admin_area/index.php",
    "admin/controlpanel.php", "admin.php", "admincp/index.asp", "admincp/login.asp",
    "admincp/index.html", "admin/account.html", "adminpanel.html", "webadmin.html",
    "webadmin/index.html", "webadmin/login.html", "admin/admin_login.html", "admin_login.html",
    "panel-administracion/login.html", "admin/controlpanel.html", "admin.html", "admin/cp.html",
    "cp.html", "administrator/index.html", "administrator/login.html", "administrator/account.html",
    "administrator.html", "login.html", "modelsearch/login.html", "moderator.html",
    "moderator/login.html", "moderator/admin.html", "account.html", "controlpanel.html",
    "admincontrol.html", "admin_login.html", "panel-administracion/login.php", "wp-login.php",
    "wp-admin/", "login.php", "user.php", "cpanel/", "cpanel.php", "cp/"
]

def scan_site(site):
    # Ensure site starts with http or https
    if not site.startswith("http"):
        # Try https by default
        base_urls = [f"https://{site}", f"https://{site}"]
    else:
        base_urls = [site]

    print(f"\nChecking for available admin panels on {site}...\n")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    found = False
    for base_url in base_urls:
        base_url = base_url.rstrip("/")
        try:
            # Check if site is up
            requests.get(base_url, timeout=5, headers=headers)
        except requests.RequestException:
            # Fallback to http if https fails
            if base_url.startswith("https"):
                base_url = base_url.replace("https://", "http://")
            else:
                print(f"Error: Could not connect to {base_url}")
                continue

        for path in ADMIN_PATHS:
            url = f"{base_url}/{path}"
            try:
                response = requests.get(url, timeout=5, headers=headers)
                status = response.status_code
                
                if status == 200:
                    print(f"[\033[92mOK\033[0m] => {url}")
                    found = True
                elif status == 403:
                    print(f"[\033[93m403\033[0m] {url} - Forbidden")
                elif status == 401:
                    print(f"[\033[93m401\033[0m] {url} - Unauthorized")
                elif status == 404:
                    # Gracefully handle 404
                    pass
                else:
                    print(f"[{status}] {url}")
                    
            except requests.RequestException:
                pass

    if not found:
        print("\nNo public admin panels found with common paths.")

def main():
    print("""
    =========================================
          ADMIN PANEL FINDER (PYTHON)
    =========================================
    """)
    
    try:
        site = input("Enter Site Name (ex: example.com or www.example.com): ").strip()
        if not site:
            print("Error: Site name cannot be empty.")
            return
            
        scan_site(site)
        
        print("\n" + "="*60)
        print("Legal Disclaimer: This tool is intended for ethical security testing")
        print("and educational purposes only. Unauthorized scanning of websites")
        print("without permission is illegal and punishable by law. Always")
        print("obtain proper authorization before using this tool.")
        print("="*60)
        
    except KeyboardInterrupt:
        print("\n\nScan interrupted by user.")
        sys.exit()

if __name__ == "__main__":
    main()
