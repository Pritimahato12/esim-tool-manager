
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    Image,
    KeepTogether,
)

from reportlab.graphics.shapes import (
    Drawing,
    Rect,
    String,
    Line,
    Polygon,
)

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "docs"
SCREENSHOT_DIR = DOCS_DIR / "screenshots"

OUTPUT_FILE = DOCS_DIR / "eSim_Tool_Manager_Report.pdf"

DOCS_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# SCREENSHOTS
# --------------------------------------------------

screenshots = [
    ("01_application_menu.png", "Figure 1: Main application menu"),
    ("02_installed_tools.png", "Figure 2: Installed system tools"),
    ("03_tool_versions.png", "Figure 3: Software version checking"),
    ("04_python_dependencies.png", "Figure 4: Python dependency checking"),
    ("05_test_results.png", "Figure 5: Automated test results"),
]

# --------------------------------------------------
# DOCUMENT SETUP
# --------------------------------------------------

doc = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=55,
    bottomMargin=55,
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontSize=25,
    leading=32,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=18,
))

styles.add(ParagraphStyle(
    name="CoverSubtitle",
    parent=styles["Normal"],
    fontSize=14,
    leading=21,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#52657A"),
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading1"],
    fontSize=17,
    leading=22,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=12,
    spaceAfter=10,
))

styles.add(ParagraphStyle(
    name="SubHeading",
    parent=styles["Heading2"],
    fontSize=12,
    leading=16,
    textColor=colors.HexColor("#245B91"),
    spaceBefore=9,
    spaceAfter=5,
))

styles.add(ParagraphStyle(
    name="BodyTextCustom",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=15,
    alignment=TA_LEFT,
    spaceAfter=7,
))

styles.add(ParagraphStyle(
    name="CaptionCustom",
    parent=styles["Normal"],
    fontSize=9,
    leading=13,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#52657A"),
))

styles.add(ParagraphStyle(
    name="CoverLabel",
    parent=styles["Normal"],
    fontSize=10,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#52657A"),
))

story = []


def create_architecture_diagram():
    """Create the project architecture diagram."""

    drawing = Drawing(480, 340)

    navy = colors.HexColor("#17365D")
    blue = colors.HexColor("#245B91")
    light_blue = colors.HexColor("#EAF1F8")
    grey = colors.HexColor("#52657A")

    def add_box(x, y, width, height, label,
                fill, font_size=9, text_color=colors.black):

        drawing.add(Rect(
            x, y, width, height,
            rx=6, ry=6,
            fillColor=fill,
            strokeColor=navy,
            strokeWidth=1
        ))

        drawing.add(String(
            x + width / 2,
            y + height / 2 - 3,
            label,
            textAnchor="middle",
            fontName="Helvetica-Bold",
            fontSize=font_size,
            fillColor=text_color
        ))

    def add_arrow(x1, y1, x2, y2):
        drawing.add(Line(
            x1, y1, x2, y2,
            strokeColor=grey,
            strokeWidth=1.2
        ))

        drawing.add(Polygon(
            [
                x2, y2,
                x2 - 4, y2 + 7,
                x2 + 4, y2 + 7
            ],
            fillColor=grey,
            strokeColor=grey
        ))

    # User
    add_box(175, 300, 130, 28, "USER", navy, 11, colors.white)

    # Main application
    add_arrow(240, 300, 240, 280)
    add_box(
        140, 250, 200, 30,
        "main.py - Main Application",
        blue, 10, colors.white
    )

    # Application modules
    add_arrow(240, 250, 240, 230)

    module_boxes = [
        (15, 185, "Tool Checker"),
        (175, 185, "Version Checker"),
        (335, 185, "Installer"),
        (15, 135, "Updater"),
        (175, 135, "Dependency Checker"),
        (335, 135, "Dependency Installer"),
    ]

    for x, y, label in module_boxes:
        add_box(x, y, 130, 30, label, light_blue, 8.5, navy)

    # Connect application to modules
    add_arrow(240, 230, 240, 218)
    add_arrow(80, 218, 400, 218)
    add_arrow(80, 218, 80, 215)
    add_arrow(240, 218, 240, 215)
    add_arrow(400, 218, 400, 215)

    add_arrow(80, 218, 80, 165)
    add_arrow(240, 218, 240, 165)
    add_arrow(400, 218, 400, 165)

    # Configuration and logging
    add_arrow(240, 135, 240, 115)

    add_box(
        70, 65, 150, 35,
        "tools.json\nConfiguration",
        light_blue, 9, navy
    )

    add_box(
        260, 65, 150, 35,
        "Logger\nActivity and Errors",
        light_blue, 9, navy
    )

    add_arrow(240, 115, 145, 100)
    add_arrow(240, 115, 335, 100)

    drawing.add(String(
        240, 25,
        "System commands and terminal output",
        textAnchor="middle",
        fontName="Helvetica",
        fontSize=8,
        fillColor=grey
    ))

    return drawing


def add_heading(text):
    story.append(Paragraph(text, styles["SectionHeading"]))

def add_subheading(text):
    story.append(Paragraph(text, styles["SubHeading"]))

def add_text(text):
    story.append(Paragraph(text, styles["BodyTextCustom"]))

def add_bullets(items):
    for item in items:
        add_text("&#8226; " + item)

def add_table(data, widths=None):
    table = Table(data, colWidths=widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("LEADING", (0, 0), (-1, -1), 12),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCD5DF")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F2F5F8")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(table)
    story.append(Spacer(1, 12))

# --------------------------------------------------
# COVER PAGE
# --------------------------------------------------

story.append(Spacer(1, 1.1 * inch))

story.append(Paragraph(
    "eSim Automated Tool Manager",
    styles["CoverTitle"]
))

story.append(Paragraph(
    "PROJECT DESIGN &amp; IMPLEMENTATION REPORT",
    styles["CoverSubtitle"]
))

story.append(Spacer(1, 0.5 * inch))

story.append(Paragraph(
    "FOSSEE Semester Long Internship",
    styles["CoverSubtitle"]
))

story.append(Paragraph(
    "Autumn 2026 | Task 5",
    styles["CoverSubtitle"]
))

story.append(Spacer(1, 0.8 * inch))

story.append(Paragraph("SUBMITTED BY", styles["CoverLabel"]))

story.append(Spacer(1, 8))

story.append(Paragraph(
    "<b>Priti Kumari Mahato</b>",
    styles["CoverSubtitle"]
))

story.append(Spacer(1, 0.7 * inch))

story.append(Paragraph(
    "PROJECT REPOSITORY",
    styles["CoverLabel"]
))

story.append(Paragraph(
    "github.com/Pritimahato12/esim-tool-manager",
    styles["CoverLabel"]
))

story.append(Spacer(1, 0.5 * inch))

story.append(Paragraph(
    "November 2026",
    styles["CoverLabel"]
))

story.append(PageBreak())

# --------------------------------------------------
# ABSTRACT
# --------------------------------------------------

add_heading("Abstract")

add_text(
    "The eSim Automated Tool Manager is a Python-based command-line "
    "application developed to simplify the management of development "
    "tools and Python dependencies in a Linux environment. It provides "
    "features for tool detection, version checking, installation, "
    "updating, dependency management, logging, and automated testing."
)

add_text(
    "The application follows a modular architecture and uses JSON "
    "configuration to maintain information about supported tools "
    "and Python packages."
)


story.append(Spacer(1, 10))
story.append(create_architecture_diagram())
story.append(Spacer(1, 15))


# --------------------------------------------------
# INTRODUCTION
# --------------------------------------------------

add_heading("1. Introduction")

add_text(
    "Managing development tools manually can be time-consuming. "
    "Users need to check whether required tools are installed, "
    "identify their versions, and install or update missing software."
)

add_text(
    "This project provides a centralized command-line interface "
    "for these operations. It was developed and tested on Ubuntu "
    "using Windows Subsystem for Linux 2 (WSL2)."
)

add_heading("2. Project Objectives")

add_bullets([
    "Automatically detect installed development tools.",
    "Retrieve installed software versions.",
    "Install missing system tools using APT.",
    "Update installed system tools.",
    "Check and install Python dependencies.",
    "Maintain application logs for troubleshooting.",
    "Use automated tests to validate application functionality.",
])

# --------------------------------------------------
# TECHNOLOGIES
# --------------------------------------------------

add_heading("3. Technologies Used")

add_table([
    ["Technology", "Purpose"],
    ["Python", "Application development"],
    ["Ubuntu / WSL2", "Development and execution environment"],
    ["APT", "Linux system package management"],
    ["pip", "Python package management"],
    ["JSON", "Tool and dependency configuration"],
    ["Pytest", "Automated testing"],
    ["Git and GitHub", "Version control and project hosting"],
    ["Python logging", "Application activity and error logging"],
])

# --------------------------------------------------
# ARCHITECTURE
# --------------------------------------------------

add_heading("4. System Architecture")

add_text(
    "The application follows a modular architecture. The main "
    "application receives user input and calls the appropriate "
    "module. Configuration information is loaded from tools.json. "
    "Important application events are recorded by the logger."
)

add_table([
    ["Component", "Responsibility"],
    ["User", "Selects operations from the command-line menu."],
    ["main.py", "Coordinates the application and calls modules."],
    ["Tool Checker", "Detects installed system tools."],
    ["Version Checker", "Retrieves software version information."],
    ["Installer", "Installs missing supported system tools."],
    ["Updater", "Updates installed system tools."],
    ["Dependency Checker", "Checks installed Python packages."],
    ["Dependency Installer", "Installs missing Python packages."],
    ["tools.json", "Stores tool and dependency configuration."],
    ["Logger", "Records application activities and errors."],
])

add_text(
    "<b>Workflow:</b> User → Main Application → Selected Module "
    "→ Configuration / System Commands → Terminal Output and Logs."
)

# --------------------------------------------------
# MODULE BREAKDOWN
# --------------------------------------------------

add_heading("5. Module-wise Explanation")

modules = [
    ("main.py", "Displays the menu and coordinates application operations."),
    ("modules/tool_checker.py", "Uses executable-path detection to identify installed tools."),
    ("modules/version_checker.py", "Runs version commands and retrieves software versions."),
    ("modules/installer.py", "Installs supported missing system tools using APT after confirmation."),
    ("modules/updater.py", "Updates supported installed system tools using APT."),
    ("modules/dependency_checker.py", "Checks Python modules and retrieves package versions."),
    ("modules/dependency_installer.py", "Installs supported missing Python packages using pip."),
    ("modules/logger.py", "Maintains application logs using a rotating file handler."),
]

for name, description in modules:
    add_subheading(name)
    add_text(description)

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

add_heading("6. Configuration Management")

add_text(
    "The application uses config/tools.json to store information "
    "about supported system tools and Python dependencies. "
    "This configuration-driven approach allows the supported tool "
    "list to be maintained without changing the overall application design."
)

add_heading("7. Supported Tools and Dependencies")

add_table([
    ["System Tools", "Detected Version"],
    ["Python", "3.14.4"],
    ["Git", "2.53.0"],
    ["Ngspice", "45.2"],
    ["KiCad", "9.0.8"],
])

add_table([
    ["Python Dependency", "Detected Version"],
    ["NumPy", "2.5.5"],
    ["Requests", "2.34.2"],
    ["Pytest", "9.2.0"],
])

add_text(
    "The versions above are the results recorded during the "
    "project demonstration on 27 November 2026."
)

# --------------------------------------------------
# APPLICATION MENU
# --------------------------------------------------

add_heading("8. Application Workflow")

add_text(
    "The application presents seven menu options:"
)

add_bullets([
    "Check Installed Tools",
    "Check Tool Versions",
    "Install Missing Tools",
    "Update Installed Tools",
    "Check Python Dependencies",
    "Install Missing Python Dependencies",
    "Exit",
])

add_text(
    "The user selects an option, the corresponding module performs "
    "the requested operation, and the result is displayed in the terminal."
)

# --------------------------------------------------
# SCREENSHOTS
# --------------------------------------------------

add_heading("9. Implementation Screenshots")

for filename, caption in screenshots:
    image_path = SCREENSHOT_DIR / filename

    if not image_path.exists():
        raise FileNotFoundError(
            f"Required screenshot not found: {image_path}"
        )

    story.append(Spacer(1, 8))
    story.append(Paragraph(caption, styles["SubHeading"]))

    screenshot = Image(
        str(image_path),
        width=6.7 * inch,
        height=5.0 * inch,
        kind="proportional",
    )

    story.append(
        KeepTogether([
            screenshot,
            Spacer(1, 10),
        ])
    )

# --------------------------------------------------
# TESTING
# --------------------------------------------------

story.append(PageBreak())

add_heading("10. Testing and Validation")

add_text(
    "The project uses Pytest to validate its functionality. "
    "The latest test execution collected 17 tests and all 17 passed."
)

add_table([
    ["Test Area", "Result"],
    ["Tool detection", "Passed"],
    ["Missing tool detection", "Passed"],
    ["Python dependency checking", "Passed"],
    ["Dependency installation", "Passed"],
    ["System tool installation", "Passed"],
    ["System tool updating", "Passed"],
    ["Version checking", "Passed"],
    ["Error and cancellation handling", "Passed"],
])

add_heading("Automated Test Summary")

add_table([
    ["Metric", "Result"],
    ["Total tests", "17"],
    ["Passed", "17"],
    ["Failed", "0"],
    ["Execution time", "0.05 seconds"],
])

add_heading("Dependency Validation")

add_text(
    "The command python -m pip check was executed to validate "
    "the Python environment. The terminal returned: "
    "<b>No broken requirements found.</b>"
)

# --------------------------------------------------
# LIMITATIONS
# --------------------------------------------------

add_heading("11. Limitations")

add_bullets([
    "System tool installation and updating currently support APT-based Linux systems.",
    "Administrator privileges may be required for system package operations.",
    "The supported tool list is maintained in the JSON configuration file.",
    "The application currently uses a command-line interface.",
])

# --------------------------------------------------
# FUTURE IMPROVEMENTS
# --------------------------------------------------

add_heading("12. Future Improvements")

add_bullets([
    "Support additional Linux package managers.",
    "Add support for more development tools.",
    "Introduce a graphical user interface.",
    "Improve compatibility checks across Linux distributions.",
    "Add more automated integration tests.",
    "Improve automatic dependency resolution.",
])

# --------------------------------------------------
# CONCLUSION
# --------------------------------------------------

add_heading("13. Conclusion")

add_text(
    "The eSim Automated Tool Manager demonstrates a modular "
    "approach to managing system tools and Python dependencies. "
    "It combines software detection, version checking, installation, "
    "updating, logging, and automated testing in a single command-line "
    "application."
)

add_text(
    "The successful execution of the application and its 17 passing "
    "automated tests demonstrate the implemented functionality "
    "within the tested Ubuntu WSL2 environment."
)

add_heading("Project Repository")

add_text(
    "GitHub: https://github.com/Pritimahato12/esim-tool-manager"
)

# --------------------------------------------------
# PAGE HEADER AND FOOTER
# --------------------------------------------------

def add_page_number(canvas, document):
    canvas.saveState()

    page_number = canvas.getPageNumber()

    if page_number > 1:
        canvas.setStrokeColor(colors.HexColor("#CCD5DF"))
        canvas.line(50, 40, A4[0] - 50, 40)

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#52657A"))

        canvas.drawString(
            50, 27, "eSim Automated Tool Manager | FOSSEE Task 5"
        )

        canvas.drawRightString(
            A4[0] - 50, 27, f"Page {page_number}"
        )

    canvas.restoreState()

# --------------------------------------------------
# GENERATE PDF
# --------------------------------------------------

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number,
)

print("\n========================================")
print(" PDF REPORT GENERATED SUCCESSFULLY")
print("========================================")
print(f"Report location: {OUTPUT_FILE}")
print(f"Report size: {OUTPUT_FILE.stat().st_size / 1024:.2f} KB")
print("========================================")
