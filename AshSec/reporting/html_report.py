
import html
from datetime import datetime
from pathlib import Path


# --------------------------------------------------
# MODULE DISPLAY CONFIGURATION
# --------------------------------------------------

MODULE_STYLES = {
    "dns": ("🌐", "DNS Intelligence"),
    "network_info": ("🔗", "Network Intelligence"),
    "port_scanner": ("🔍", "Port Scanner"),
    "asset_discovery": ("📡", "Asset Discovery"),
    "http_intelligence": ("🛡️", "HTTP Intelligence"),
    "web_recon": ("🧭", "Web Reconnaissance")
}


# --------------------------------------------------
# GENERIC DATA RENDERER
# --------------------------------------------------

def render_module_data(data):

    if isinstance(data, dict):

        if not data:
            return "<p class='empty'>No data available.</p>"

        content = "<div class='data-container'>"

        for key, value in data.items():

            safe_key = html.escape(str(key))

            content += f"""
            <div class="data-item">

                <h4>{safe_key.replace("_", " ").title()}</h4>

                {render_module_data(value)}

            </div>
            """

        content += "</div>"

        return content

    elif isinstance(data, list):

        if not data:
            return "<p class='empty'>No records found.</p>"

        content = "<ul class='data-list'>"

        for item in data:

            content += f"""
            <li>
                {render_module_data(item)}
            </li>
            """

        content += "</ul>"

        return content

    elif data is None:

        return "<span class='value-null'>None</span>"

    elif isinstance(data, bool):

        return f"<span class='value'>{str(data)}</span>"

    else:

        safe_value = html.escape(str(data))

        return f"<span class='value'>{safe_value}</span>"


# --------------------------------------------------
# ASSET DISCOVERY RENDERER
# --------------------------------------------------

def render_asset_discovery(data):

    found_paths = data.get("found_paths", {})

    if not isinstance(found_paths, dict) or not found_paths:

        return "<p class='empty'>No assets discovered.</p>"

    rows = ""

    for asset_name, asset_data in found_paths.items():

        hostname = "N/A"
        ip_address = "N/A"
        status_code = "N/A"

        if isinstance(asset_data, str):

            parts = asset_data.split()

            if len(parts) >= 3:

                hostname = parts[0]
                ip_address = parts[1]
                status_code = parts[2]

            else:

                hostname = asset_data

        else:

            hostname = str(asset_data)

        safe_name = html.escape(str(asset_name))
        safe_hostname = html.escape(str(hostname))
        safe_ip = html.escape(str(ip_address))
        safe_status = html.escape(str(status_code))

        rows += f"""
        <tr>

            <td>{safe_name}</td>

            <td class="hostname-cell">
                {safe_hostname}
            </td>

            <td class="ip-cell">
                {safe_ip}
            </td>

            <td>
                <span class="status-code">
                    {safe_status}
                </span>
            </td>

        </tr>
        """

    return f"""
    <div class="table-container">

        <table class="asset-table">

            <thead>

                <tr>
                    <th>Asset Name</th>
                    <th>Hostname / URL</th>
                    <th>IP Address</th>
                    <th>HTTP Status</th>
                </tr>

            </thead>

            <tbody>
                {rows}
            </tbody>

        </table>

    </div>
    """


# --------------------------------------------------
# PORT SCANNER RENDERER
# --------------------------------------------------

def render_port_scanner(data):

    scan_details = data.get("scan_details", {})
    summary = data.get("summary", {})

    if not isinstance(scan_details, dict):
        scan_details = {}

    if not isinstance(summary, dict):
        summary = {}

    # Summary information
    scan_duration = summary.get("Scan Duration", "N/A")
    total_scanned = summary.get("Total Scanned", "N/A")
    open_ports = summary.get("OPEN Ports", "0")

    # Generate table rows
    rows = ""

    for port_id, port_info in scan_details.items():

        parts = str(port_info).split()

        port_number = str(port_id)
        status = "Unknown"
        service = "Unknown"

        if len(parts) >= 3:

            port_number = parts[0]
            status = parts[1]
            service = " ".join(parts[2:])

        elif len(parts) == 2:

            port_number = parts[0]
            status = parts[1]

        safe_port = html.escape(port_number)
        safe_status = html.escape(status)
        safe_service = html.escape(service)

        rows += f"""
        <tr>

            <td class="port-number">
                {safe_port}
            </td>

            <td>
                <span class="port-status">
                    {safe_status}
                </span>
            </td>

            <td>
                {safe_service}
            </td>

        </tr>
        """

    if not rows:

        rows = """
        <tr>
            <td colspan="3">
                No open ports detected.
            </td>
        </tr>
        """

    safe_duration = html.escape(str(scan_duration))
    safe_total = html.escape(str(total_scanned))
    safe_open = html.escape(str(open_ports))

    return f"""

    <div class="port-summary">

        <div class="port-stat">

            <h3>{safe_open}</h3>
            <p>Open Ports</p>

        </div>

        <div class="port-stat">

            <h3>{safe_total}</h3>
            <p>Total Scanned</p>

        </div>

        <div class="port-stat">

            <h3>{safe_duration}</h3>
            <p>Scan Duration</p>

        </div>

    </div>

    <h3 class="table-heading">
        Open Port Details
    </h3>

    <div class="table-container">

        <table class="asset-table">

            <thead>

                <tr>
                    <th>Port Number</th>
                    <th>Status</th>
                    <th>Service</th>
                </tr>

            </thead>

            <tbody>
                {rows}
            </tbody>

        </table>

    </div>

    """


# --------------------------------------------------
# HTML CONTENT GENERATOR
# --------------------------------------------------

def generate_html_content(data):

    target = html.escape(str(data.get("target", "Unknown")))
    version = html.escape(str(data.get("version", "Unknown")))

    generated_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    modules = data.get("modules", {})

    if not isinstance(modules, dict):
        modules = {}

    total_modules = len(modules)

    navigation_html = ""
    module_views_html = ""
    overview_cards_html = ""

    # Generate individual module pages
    for index, (module_name, module_data) in enumerate(modules.items()):

        icon, display_name = MODULE_STYLES.get(
            module_name,
            ("📦", module_name.replace("_", " ").title())
        )

        safe_display_name = html.escape(display_name)

        view_id = f"module-view-{index}"

        # Navigation button
        navigation_html += f"""

        <button
            class="nav-button"
            data-target="{view_id}"
            onclick="showView('{view_id}', this)">

            <span class="nav-icon">{icon}</span>

            <span>{safe_display_name}</span>

        </button>

        """

        # Select module renderer
        if module_name == "asset_discovery":

            module_content = render_asset_discovery(module_data)

        elif module_name == "port_scanner":

            module_content = render_port_scanner(module_data)

        else:

            module_content = render_module_data(module_data)

        # Individual module page
        module_views_html += f"""

        <section class="page-view" id="{view_id}">

            <div class="page-heading">

                <div class="heading-icon">
                    {icon}
                </div>

                <div>

                    <h2>{safe_display_name}</h2>

                    <p>
                        Collected assessment information
                    </p>

                </div>

            </div>

            <div class="module-content">

                {module_content}

            </div>

        </section>

        """

        # Overview card
        overview_cards_html += f"""

        <div class="module-card"
             onclick="showView('{view_id}', null)">

            <div class="card-icon">
                {icon}
            </div>

            <h3>{safe_display_name}</h3>

            <p>View collected results</p>

            <span class="card-link">
                Explore module →
            </span>

        </div>

        """

    if not modules:

        overview_cards_html = """
        <p class="empty">
            No modules have collected data.
        </p>
        """

    # --------------------------------------------------
    # HTML DOCUMENT
    # --------------------------------------------------

    html_content = f"""

    <!DOCTYPE html>

    <html lang="en">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>AshSec Security Dashboard</title>

        <style>

            * {{

                box-sizing: border-box;
                margin: 0;
                padding: 0;

            }}

            body {{

                font-family: Arial, sans-serif;
                background: #f1f5f9;
                color: #1e293b;
                min-height: 100vh;

            }}

            /* HEADER */

            .header {{

                background: #172554;
                color: white;
                padding: 22px 35px;

                display: flex;
                justify-content: space-between;
                align-items: center;

                flex-wrap: wrap;
                gap: 15px;

            }}

            .brand {{

                display: flex;
                align-items: center;
                gap: 12px;

            }}

            .brand-icon {{

                font-size: 30px;

            }}

            .brand h1 {{

                font-size: 25px;

            }}

            .brand p {{

                color: #cbd5e1;
                font-size: 13px;
                margin-top: 4px;

            }}

            .report-status {{

                background: #164e63;
                color: #a5f3fc;

                padding: 8px 14px;
                border-radius: 20px;
                font-size: 12px;

            }}

            /* NAVIGATION */

            .navbar {{

                background: white;
                padding: 12px 25px;

                display: flex;
                align-items: center;
                gap: 8px;

                overflow-x: auto;

                border-bottom: 1px solid #e2e8f0;

                position: sticky;
                top: 0;
                z-index: 100;

            }}

            .nav-button {{

                border: none;
                background: transparent;

                color: #64748b;

                padding: 12px 15px;
                border-radius: 7px;

                cursor: pointer;
                white-space: nowrap;

                font-size: 13px;
                font-weight: 600;

                transition: 0.25s ease;

            }}

            .nav-button:hover {{

                background: #eff6ff;
                color: #1d4ed8;

                transform: translateY(-2px);

            }}

            .nav-button.active {{

                background: #1d4ed8;
                color: white;

                box-shadow: 0 4px 10px
                rgba(29,78,216,0.2);

            }}

            .nav-icon {{

                margin-right: 5px;

            }}

            /* MAIN LAYOUT */

            .container {{

                max-width: 1250px;
                margin: 30px auto;
                padding: 0 25px;

            }}

            .page-view {{

                display: none;
                animation: fadeIn 0.3s ease;

            }}

            .page-view.active {{

                display: block;

            }}

            @keyframes fadeIn {{

                from {{

                    opacity: 0;
                    transform: translateY(8px);

                }}

                to {{

                    opacity: 1;
                    transform: translateY(0);

                }}

            }}

            /* OVERVIEW */

            .welcome {{

                margin-bottom: 25px;

            }}

            .welcome h2 {{

                font-size: 26px;
                color: #172554;
                margin-bottom: 8px;

            }}

            .welcome p {{

                color: #64748b;

            }}

            .info-panel {{

                background: white;
                border: 1px solid #e2e8f0;

                padding: 22px;
                border-radius: 12px;

                margin-bottom: 25px;

                box-shadow: 0 3px 12px
                rgba(15,23,42,0.04);

            }}

            .info-panel h3 {{

                margin-bottom: 12px;
                color: #172554;

            }}

            .info-panel p {{

                margin: 6px 0;
                color: #475569;
                overflow-wrap: anywhere;

            }}

            .overview-stat {{

                background: linear-gradient(
                    135deg,
                    #172554,
                    #1d4ed8
                );

                color: white;
                padding: 25px;
                border-radius: 12px;
                margin-bottom: 25px;

            }}

            .overview-stat h3 {{

                font-size: 35px;
                margin-bottom: 5px;

            }}

            .overview-stat p {{

                color: #dbeafe;

            }}

            /* MODULE CARDS */

            .section-title {{

                font-size: 21px;
                margin-bottom: 18px;
                color: #172554;

            }}

            .module-grid {{

                display: grid;

                grid-template-columns: repeat(
                    auto-fit,
                    minmax(230px, 1fr)
                );

                gap: 18px;

            }}

            .module-card {{

                background: white;
                padding: 24px;

                border: 1px solid #e2e8f0;
                border-radius: 12px;

                cursor: pointer;

                transition: 0.25s ease;

                position: relative;
                overflow: hidden;

            }}

            .module-card:hover {{

                transform: translateY(-6px);

                box-shadow: 0 12px 25px
                rgba(15,23,42,0.10);

                border-color: #93c5fd;

            }}

            .module-card::before {{

                content: "";

                position: absolute;
                left: 0;
                top: 0;

                width: 4px;
                height: 100%;

                background: #2563eb;
                opacity: 0;

                transition: 0.25s ease;

            }}

            .module-card:hover::before {{

                opacity: 1;

            }}

            .card-icon {{

                font-size: 35px;
                margin-bottom: 15px;

            }}

            .module-card h3 {{

                color: #172554;
                font-size: 17px;
                margin-bottom: 8px;

            }}

            .module-card p {{

                color: #64748b;
                font-size: 13px;
                margin-bottom: 18px;

            }}

            .card-link {{

                color: #2563eb;
                font-size: 13px;
                font-weight: bold;

            }}

            /* MODULE PAGES */

            .page-heading {{

                display: flex;
                align-items: center;
                gap: 15px;

                background: white;
                padding: 23px;

                border-radius: 12px;
                margin-bottom: 20px;

                border: 1px solid #e2e8f0;

            }}

            .heading-icon {{

                font-size: 35px;
                background: #eff6ff;

                padding: 12px;
                border-radius: 10px;

            }}

            .page-heading h2 {{

                color: #172554;
                margin-bottom: 5px;

            }}

            .page-heading p {{

                color: #64748b;
                font-size: 13px;

            }}

            .module-content {{

                background: white;
                padding: 25px;

                border-radius: 12px;
                border: 1px solid #e2e8f0;

                box-shadow: 0 3px 12px
                rgba(15,23,42,0.04);

            }}

            .data-container {{

                border-left: 2px solid #dbeafe;
                padding-left: 15px;

            }}

            .data-item {{

                background: #f8fafc;
                padding: 15px;

                margin: 12px 0;
                border-radius: 8px;

                transition: 0.2s ease;
                overflow-wrap: anywhere;

            }}

            .data-item:hover {{

                background: #eff6ff;
                transform: translateX(3px);

            }}

            .data-item h4 {{

                color: #334155;
                margin-bottom: 10px;
                text-transform: capitalize;

            }}

            .data-list {{

                padding-left: 22px;

            }}

            .data-list li {{

                margin: 8px 0;
                color: #475569;
                overflow-wrap: anywhere;

            }}

            .value {{

                color: #334155;
                overflow-wrap: anywhere;

            }}

            .value-null,
            .empty {{

                color: #94a3b8;
                font-style: italic;

            }}

            /* TABLES */

            .table-container {{

                width: 100%;
                overflow-x: auto;
                margin-top: 15px;

            }}

            .asset-table {{

                width: 100%;
                border-collapse: collapse;

                background: white;
                min-width: 650px;

            }}

            .asset-table th {{

                background: #172554;
                color: white;

                padding: 15px;
                text-align: left;
                font-size: 13px;

            }}

            .asset-table td {{

                padding: 15px;

                border-bottom: 1px solid #e2e8f0;

                color: #334155;
                font-size: 14px;

            }}

            .asset-table tbody tr {{

                transition: 0.2s ease;

            }}

            .asset-table tbody tr:hover {{

                background: #eff6ff;

            }}

            .hostname-cell {{

                min-width: 200px;

            }}

            .ip-cell {{

                min-width: 150px;
                font-family: monospace;

            }}

            .status-code {{

                display: inline-block;

                background: #e2e8f0;
                color: #334155;

                padding: 5px 12px;
                border-radius: 20px;

                font-weight: bold;
                font-size: 12px;

            }}

            /* PORT SCANNER */

            .port-summary {{

                display: grid;

                grid-template-columns: repeat(
                    auto-fit,
                    minmax(150px, 1fr)
                );

                gap: 15px;
                margin-bottom: 25px;

            }}

            .port-stat {{

                background: #eff6ff;

                border: 1px solid #dbeafe;
                padding: 20px;

                border-radius: 10px;
                transition: 0.2s ease;

            }}

            .port-stat:hover {{

                transform: translateY(-4px);

                box-shadow: 0 6px 15px
                rgba(15,23,42,0.08);

            }}

            .port-stat h3 {{

                color: #1d4ed8;
                font-size: 24px;
                margin-bottom: 8px;
                overflow-wrap: anywhere;

            }}

            .port-stat p {{

                color: #64748b;
                font-size: 13px;

            }}

            .table-heading {{

                color: #172554;
                margin-bottom: 12px;

            }}

            .port-number {{

                font-family: monospace;
                font-weight: bold;

            }}

            .port-status {{

                display: inline-block;

                background: #e2e8f0;
                color: #334155;

                padding: 5px 12px;
                border-radius: 20px;

                font-size: 12px;
                font-weight: bold;

            }}

            /* FOOTER */

            footer {{

                text-align: center;
                padding: 25px;

                color: #64748b;
                font-size: 13px;

            }}

            /* RESPONSIVE */

            @media(max-width: 600px) {{

                .header {{

                    padding: 20px;

                }}

                .container {{

                    padding: 0 12px;

                }}

                .module-content {{

                    padding: 15px;

                }}

                .navbar {{

                    padding: 10px;

                }}

            }}

        </style>

    </head>


    <body>

        <!-- HEADER -->

        <header class="header">

            <div class="brand">

                <div class="brand-icon">
                    🛡️
                </div>

                <div>

                    <h1>AshSec v{version}</h1>

                    <p>
                        Security Assessment Dashboard
                    </p>

                </div>

            </div>

            <div class="report-status">
                ● Report Generated
            </div>

        </header>


        <!-- NAVIGATION -->

        <nav class="navbar">

            <button
                class="nav-button active"
                onclick="showView('overview', this)">

                <span class="nav-icon">📊</span>
                Overview

            </button>

            {navigation_html}

        </nav>


        <!-- MAIN CONTENT -->

        <main class="container">


            <!-- OVERVIEW PAGE -->

            <section class="page-view active" id="overview">

                <div class="welcome">

                    <h2>Assessment Overview</h2>

                    <p>
                        Welcome to your AshSec reconnaissance dashboard.
                    </p>

                </div>


                <div class="info-panel">

                    <h3>Assessment Information</h3>

                    <p>
                        <strong>Target:</strong> {target}
                    </p>

                    <p>
                        <strong>Version:</strong> {version}
                    </p>

                    <p>
                        <strong>Generated:</strong> {generated_at}
                    </p>

                </div>


                <div class="overview-stat">

                    <h3>{total_modules}</h3>

                    <p>Modules Collected</p>

                </div>


                <h2 class="section-title">
                    Reconnaissance Modules
                </h2>


                <div class="module-grid">

                    {overview_cards_html}

                </div>

            </section>


            <!-- INDIVIDUAL MODULE PAGES -->

            {module_views_html}


        </main>


        <!-- FOOTER -->

        <footer>

            AshSec v{version} |

            Authorized Security Assessment Only

        </footer>


        <!-- JAVASCRIPT NAVIGATION -->

        <script>

            function showView(viewId, clickedButton) {{

                // Hide all pages
                const pages = document.querySelectorAll(
                    ".page-view"
                );

                pages.forEach(page => {{

                    page.classList.remove("active");

                }});


                // Show selected page
                const selectedPage = document.getElementById(
                    viewId
                );

                if (selectedPage) {{

                    selectedPage.classList.add("active");

                }}


                // Update navigation
                const buttons = document.querySelectorAll(
                    ".nav-button"
                );

                buttons.forEach(button => {{

                    button.classList.remove("active");

                }});


                if (clickedButton) {{

                    clickedButton.classList.add("active");

                }} else {{

                    const matchingButton = document.querySelector(
                        `.nav-button[data-target="${{viewId}}"]`
                    );

                    if (matchingButton) {{

                        matchingButton.classList.add("active");

                    }}

                }}


                window.scrollTo({{

                    top: 0,
                    behavior: "smooth"

                }});

            }}

        </script>

    </body>

    </html>

    """

    return html_content


# --------------------------------------------------
# HTML REPORT FILE GENERATOR
# --------------------------------------------------

def generate_html_report(data, filename="ashsec_report.html"):

    project_directory = Path(__file__).resolve().parent.parent

    report_directory = project_directory / "reports"

    report_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    report_path = report_directory / filename

    try:

        html_content = generate_html_content(data)

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(html_content)

        return {
            "status": "success",
            "file": str(report_path)
        }

    except (OSError, TypeError, ValueError) as error:

        return {
            "status": "failed",
            "error": str(error)
        }
