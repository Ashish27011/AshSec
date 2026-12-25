# 🛡️ AshSec v1.0

### Modular Security Reconnaissance & Assessment Framework

AshSec is a Python-based security reconnaissance and assessment framework designed to collect information about a target through multiple reconnaissance modules, centralize the collected results, and generate structured security assessment reports.

It provides a unified workflow for performing reconnaissance and presenting collected information through JSON reports and an HTML dashboard.

> **Authorization required:** Use AshSec only on systems you own or have explicit permission to assess.

---

## 🚀 Features

| Module | Description |
|---|---|
| **DNS Intelligence** | Collects DNS-related information about the target. |
| **Port Scanner** | Identifies accessible TCP ports and their associated services. |
| **Network Intelligence** | Collects network and IP-related information. |
| **Asset Discovery** | Searches for common paths and assets associated with the target. |
| **HTTP Intelligence** | Collects HTTP response information, cookie details, and security-header information. |
| **Web Reconnaissance** | Performs web reconnaissance using a predefined wordlist. |

### Reporting

AshSec centralizes results collected by its reconnaissance modules and generates:

- **JSON report:** Structured assessment data.
- **HTML dashboard:** A browser-based dashboard with an overview and separate module pages.

---

## 🏗️ Project Architecture

```text
AshSec/
│
├── core/
│   ├── engine.py
│   ├── results.py
│   └── validator.py
│
├── modules/
│   ├── asset_discovery/
│   │   ├── assets_discry.py
│   │   └── assets_list.py
│   │
│   ├── domain_intelligence/
│   │   └── dns_recon.py
│   │
│   ├── http_intelligence/
│   │   ├── http_analyzer.py
│   │   └── security_headers.py
│   │
│   ├── network_intelligence/
│   │   └── network_info.py
│   │
│   ├── port_scanners/
│   │   ├── port_list.py
│   │   └── port_scanner.py
│   │
│   └── web_recon/
│       ├── recon_processor.py
│       └── world_list.py
│
├── reporting/
│   ├── html_report.py
│   └── json_report.py
│
├── reports/
│   ├── ashsec_report.html
│   └── ashsec_report.json
│
├── screenshots/
│   ├── terminal-output.png
│   └── dashboard.png
│
└── main.py
```

---

## ⚙️ Execution Workflow

1. The user enters a target IP address, URL, or domain.
2. AshSec validates and processes the target.
3. The reconnaissance modules execute.
4. Module results are collected in a central results structure.
5. The reporting components generate JSON and HTML reports.
6. The HTML report can be opened in a web browser.

---

## 💻 Terminal Execution

The terminal output shows target input, execution of the reconnaissance modules, and successful generation of both reports.

![AshSec terminal execution output](AshSec/image-1.png)

---

## 🌐 HTML Security Dashboard

AshSec generates an HTML dashboard to present the collected assessment information in a structured and readable format.

![AshSec security dashboard](AshSec/output_photos/dashboard.png)

### Dashboard Sections

- Assessment Overview
- DNS Intelligence
- Port Scanner
- Network Intelligence
- Asset Discovery
- HTTP Intelligence
- Web Reconnaissance

---

## 🛠️ Technology Stack

- **Language:** Python
- **Networking:** Python socket programming
- **DNS:** DNS resolution
- **HTTP:** HTTP request and response analysis
- **Data format:** JSON
- **Dashboard:** HTML, CSS, and JavaScript

---

## ▶️ Installation & Usage

### Prerequisites

- Python 3.x
- Git
- The Python dependencies required by the project modules

### Clone the repository

```bash
git clone https://github.com/Ashish27011
```

### Navigate to the project directory

```bash
cd AshSec
```

### Run AshSec

```bash
python main.py
```

When prompted, enter an IP address, URL, or domain that you are authorized to assess.

### Generated reports

After execution, the reports are saved in the project's `reports/` directory:

```text
reports/
├── ashsec_report.json
└── ashsec_report.html
```

Open `ashsec_report.html` in a browser to view the dashboard.

> Replace `https://github.com/Ashish27011` with the actual repository URL. Add a `requirements.txt` and installation command only after verifying the project's dependencies.

---

## 📌 Project Information

| Detail | Information |
|---|---|
| Project name | AshSec |
| Version | 1.0 |
| Project type | Security reconnaissance and assessment framework |
| Language | Python |
| Architecture | Modular |
| Reporting | JSON and HTML |
| Status | Development completed |

---

## ⚠️ Limitations

- AshSec v1.0 focuses on reconnaissance and information collection.
- It is not an automatic exploitation framework.
- Results depend on target accessibility, network conditions, and module capabilities.
- An open port or discovered asset does not automatically indicate a security vulnerability.

---

## 🔐 Disclaimer

AshSec is developed for educational purposes and authorized security assessments only. Always obtain proper authorization before scanning or assessing any system, network, or application.

The developer is not responsible for unauthorized or illegal use of this tool.

---

**AshSec v1.0 | Modular Security Reconnaissance & Assessment Framework**
