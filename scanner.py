import requests
import sys
import time
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

# Common paths for admin panels - Extended for better coverage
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

def log_result(message):
    """Saves scan results to a text file for project documentation."""
    with open("scan_results.txt", "a") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {message}\n")

def check_path(base_url, path, headers):
    """Checks a specific path on the target site."""
    url = f"{base_url}/{path}"
    try:
        # allow_redirects=False is used to detect 301/302 redirects (common in security scans)
        response = requests.get(url, timeout=7, headers=headers, allow_redirects=False)
        status = response.status_code
        
        result = None
        if status == 200:
            result = f"[OK] => {url}"
            print(f"[\033[92mOK\033[0m] => {url}")
        elif status in [301, 302]:
            result = f"[REDIRECT {status}] => {url}"
            print(f"[\033[94m{status}\033[0m] {url} - Redirected")
        elif status == 403:
            print(f"[\033[93m403\033[0m] {url} - Forbidden")
        elif status == 401:
            print(f"[\033[93m401\033[0m] {url} - Unauthorized")
            
        if result:
            log_result(result)
            return True
            
    except requests.RequestException:
        pass
    return False

def scan_site(site):
    if not site.startswith("http"):
        base_urls = [f"https://{site}", f"http://{site}"]
    else:
        base_urls = [site]

    # Academic Project Requirement: Proper User-Agent to mimic a real browser
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'
    }

    print(f"\n[!] Target: {site}")
    print(f"[!] Start Time: {datetime.now().strftime('%H:%M:%S')}")
    print(f"[*] Checking for available admin panels...\n")
    
    log_result(f"--- Starting scan for: {site} ---")

    found_any = False
    
    for base_url in base_urls:
        base_url = base_url.rstrip("/")
        try:
            # Check if host is reachable
            requests.get(base_url, timeout=5, headers=headers)
        except requests.RequestException:
            continue

        # Using ThreadPoolExecutor for faster, asynchronous scanning
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(check_path, base_url, path, headers) for path in ADMIN_PATHS]
            for future in futures:
                if future.result():
                    found_any = True

    if not found_any:
        print("\nNo common public admin panels were discovered.")
    else:
        print(f"\n[+] Scan complete. Check 'scan_results.txt' for the full report.")

def main():
    print(\"\"\"
    =========================================
          CYBER SECURITY PROJECT:
          ADMIN PANEL FINDER (V2.0)
    =========================================
    \"\"\")
    
    try:
        site = input("Enter Site Name (ex: example.com): ").strip()
        if not site:
            print("Error: Site name cannot be empty.")
            return
            
        start_time = time.time()
        scan_site(site)
        end_time = time.time()
        
        print(f"[*] Total Scan Duration: {round(end_time - start_time, 2)} seconds")
        
        print("\n" + "="*60)
        print("LEGAL DISCLAIMER:")
        print("This tool is for ethical security testing and educational")
        print("purposes ONLY. Unauthorized usage against systems without")
        print("explicit permission is illegal.")
        print("="*60)
        
    except KeyboardInterrupt:
        print("\n\n[!] Scan interrupted by user.")
        sys.exit()

if __name__ == "__main__":
    main()
