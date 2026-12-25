
import socket
import time


def show_scanner(ip_addr, service_port, ports_list):

    port_scanner_report = {}
    port_scanner_report_concl = {}

    count = 0
    start_time = time.time()

    try:

        for port in ports_list:

            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as scan_socket:

                    scan_socket.settimeout(1)

                    scan_result = scan_socket.connect_ex((ip_addr, port))

                    if scan_result == 0:

                        count += 1

                        service = service_port.get(port, "Unknown")

                        port_scanner_report[port] = (
                            f"{port} OPEN {service}"
                        )

            except socket.error:
                continue

        end_time = time.time()

        total_time = end_time - start_time

        port_scanner_report_concl = {
            "Scan Duration": f"{total_time:.3f}s",
            "Total Scanned": str(len(ports_list)),
            "OPEN Ports": str(count)
        }

        print("Completed port scanning")

        return port_scanner_report, port_scanner_report_concl

    except Exception as error:

        print(f"Port scanning failed: {error}")

        return {}, {
            "Scan Duration": "N/A",
            "Total Scanned": str(len(ports_list)),
            "OPEN Ports": "0"
        }
