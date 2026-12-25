import json

from reporting import html_report
from reporting.json_report import generate_json_report
from core import validator
from core import engine
from core import results

from modules.domain_intelligences import dns_recon
from modules.network_intelligence import network_info
from modules.port_scanners import port_scanner
from modules.port_scanners import port_list
from modules.asset_discovery import assets_list, assets_discry
from modules.http_intelligence import http_analyzer, security_headers
from modules.web_recon import recon_processor, world_list


# Target validation and processing
input_take = validator.show_validator()
url_a, domain_name, ip_addr = engine.show_engin(input_take)

# Make sure the web modules get a full URL (https://...)
target_url = url_a or domain_name
if target_url and not target_url.startswith(("http://", "https://")):
    target_url = "https://" + target_url


# DNS Reconnaissance
Dns_resolve_list = dns_recon.show_dns(domain_name)


# Network Information
network_IPv4_list, network_IPv6_list, network_reverse_dns = network_info.show_ipaddr(
    domain_name, ip_addr
)


# Port Scanning
service_port, ports_list = port_list.show_ports()

Port_scanner_report, Port_scanner_report_concl = port_scanner.show_scanner(
    ip_addr, service_port, ports_list
)


# Asset Discovery
common_subdomains = assets_list.show_asset_list()

assets_result, assets_summary = assets_discry.show_assets(
    domain_name, common_subdomains
)


# HTTP Intelligence
http_data = http_analyzer.show_http(target_url)

if http_data is None:
    print(f"HTTP analysis failed: show_http() returned None for {target_url}")
    http_response, scanner_response, cookie_parser_response = None, {}, {}
else:
    http_response, scanner_response, cookie_parser_response = http_data

security_headers_list, result_security_heasers = {}, {}

# Compare with None: a 4xx/5xx requests response counts as False
if http_response is not None:
    headers_data = security_headers.show_security_headers(http_response)
    if headers_data is None:
        print("Security header check returned no data")
    else:
        security_headers_list, result_security_heasers = headers_data


# Web Reconnaissance
common_paths = world_list.show_world_list()

recon_result, recon_count_result = {}, {}
recon_data = recon_processor.show_recon(target_url, common_paths)

if recon_data is None:
    print("Web recon returned no data")
else:
    recon_result, recon_count_result = recon_data


# Centralized Results
result = results.create_results(domain_name)

result["modules"]["dns"] = Dns_resolve_list

result["modules"]["port_scanner"] = {
    "scan_details": Port_scanner_report,
    "summary": Port_scanner_report_concl
}

result["modules"]["network_info"] = {
    "ipv4": network_IPv4_list,
    "ipv6": network_IPv6_list,
    "reverse_dns": network_reverse_dns
}

result["modules"]["asset_discovery"] = {
    "found_paths": assets_result,
    "summary": assets_summary
}

result["modules"]["http_intelligence"] = {
    "http_details": scanner_response,
    "cookie_details": cookie_parser_response,
    "security_headers": result_security_heasers
}

result["modules"]["web_recon"] = {
    "results": recon_result,
    "summary": recon_count_result
}


# JSON Report Generation
report_status = generate_json_report(result)

print("\nJSON Report:")
print(json.dumps(report_status, indent=4))


# HTML Report Generation
html_report_status = html_report.generate_html_report(result)

print("\nHTML Report:")
print(json.dumps(html_report_status, indent=4))