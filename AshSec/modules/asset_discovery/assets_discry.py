import requests
import time
import socket


def show_assets(domain_name, common_subdomains):

    s_time = time.time()
    # print("Subdomain", "IP Address", "Status Code")
    assets_result = { }
    assets_summary = { }
    path_checked = 0
    path_count = 0

    for sublist in common_subdomains:
        sublist = sublist.strip()
        host = f"{sublist}.{domain_name}"
        path_checked += 1
        try:
            response = requests.get(f"http://{host}", timeout=3, allow_redirects=False)
            if response.status_code in [200, 301, 302, 401, 403]:
                ip = socket.gethostbyname(host)  
                # print(host, ip, response.status_code)
                assets_result[sublist] = f"{host}  {ip}  {response.status_code}"
                path_count += 1

        except Exception as e:
            pass
    e_time = time.time()
    Response_time = e_time - s_time
    print("completed assets")
    assets_summary.update({
        "total_path_found": path_count,
        "total_path_checked": path_checked,
        "response_time": Response_time
    })
    
    return assets_result, assets_summary
    