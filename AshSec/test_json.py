from reporting.json_report import generate_json_report

sample_data = {
    "tool": "AshSec",
    "version": "1.0",
    "target": "example.com",
    "modules": {
        "dns": {
            "status": "success"
        },
        "port_scanner": {
            "open_ports": [22, 80, 443]
        }
    }
}

result = generate_json_report(sample_data)

print(result)