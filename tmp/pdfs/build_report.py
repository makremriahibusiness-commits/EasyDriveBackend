from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, PageBreak, PageTemplate, Paragraph,
    Spacer, Table, TableStyle, Flowable, ListFlowable, ListItem, HRFlowable,
    Image as PDFImage,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon


ROOT = Path(r"C:\Users\riahi\Desktop\Projetweb")
OUTPUT = ROOT / "output" / "pdf" / "DriveEasy-Backend-Project-Report-Makrem-Riahi.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

NAVY = colors.HexColor("#18344B")
TEAL = colors.HexColor("#167C80")
GOLD = colors.HexColor("#D39A42")
INK = colors.HexColor("#24313B")
MUTED = colors.HexColor("#62717D")
PALE = colors.HexColor("#F1F6F7")
PALE_BLUE = colors.HexColor("#EAF1F5")
PALE_GOLD = colors.HexColor("#FBF5E9")
PALE_RED = colors.HexColor("#FBEEEE")
LINE = colors.HexColor("#D8E1E5")
WHITE = colors.white

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Segoe", str(FONT_DIR / "segoeui.ttf")))
pdfmetrics.registerFont(TTFont("Segoe-Bold", str(FONT_DIR / "segoeuib.ttf")))
pdfmetrics.registerFont(TTFont("Georgia", str(FONT_DIR / "georgia.ttf")))
pdfmetrics.registerFont(TTFont("Georgia-Bold", str(FONT_DIR / "georgiab.ttf")))


class ReportDoc(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        self._heading_id = 0
        self.addPageTemplates([PageTemplate(id="main", frames=[Frame(
            self.leftMargin, self.bottomMargin, self.width, self.height,
            id="normal", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
        )], onPage=draw_page)])

    def beforeDocument(self):
        super().beforeDocument()
        self._heading_id = 0

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        style_name = flowable.style.name
        if style_name not in ("H1", "H2"):
            return
        level = 0 if style_name == "H1" else 1
        text = flowable.getPlainText()
        self._heading_id += 1
        key = f"heading-{self._heading_id}"
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(text, key, level=level, closed=False)
        self.notify("TOCEntry", (level, text, self.page, key))


def draw_page(canvas, doc):
    canvas.saveState()
    page_w, page_h = A4
    if doc.page == 1:
        canvas.setFillColor(NAVY)
        canvas.rect(0, page_h - 13 * mm, page_w, 13 * mm, fill=1, stroke=0)
        canvas.setFillColor(TEAL)
        canvas.rect(0, 0, 8 * mm, page_h - 13 * mm, fill=1, stroke=0)
        canvas.setFillColor(WHITE)
        canvas.setFont("Segoe-Bold", 8)
        canvas.drawString(22 * mm, page_h - 8.5 * mm, "SESAME UNIVERSITY  /  LIM3 C")
        canvas.setFillColor(MUTED)
        canvas.setFont("Segoe", 8)
        canvas.drawRightString(page_w - 18 * mm, 12 * mm, "ACADEMIC YEAR 2026-2027")
    else:
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.65)
        canvas.line(18 * mm, page_h - 17 * mm, page_w - 18 * mm, page_h - 17 * mm)
        canvas.setFillColor(NAVY)
        canvas.setFont("Segoe-Bold", 7.5)
        canvas.drawString(18 * mm, page_h - 13 * mm, "DRIVEEASY  /  BACKEND PROJECT REPORT")
        canvas.setFillColor(MUTED)
        canvas.setFont("Segoe", 7.5)
        canvas.drawRightString(page_w - 18 * mm, page_h - 13 * mm, "MAKREM RIAHI  |  LIM3 C")
        canvas.line(18 * mm, 15 * mm, page_w - 18 * mm, 15 * mm)
        canvas.setFont("Segoe", 7.5)
        canvas.drawString(18 * mm, 10 * mm, "Web and Multimedia Application Development")
        canvas.drawRightString(page_w - 18 * mm, 10 * mm, f"{doc.page}")
    canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleMain", fontName="Georgia-Bold", fontSize=29, leading=35,
                          textColor=NAVY, spaceAfter=9, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="TitleSub", fontName="Segoe", fontSize=13, leading=19,
                          textColor=TEAL, spaceAfter=16))
styles.add(ParagraphStyle(name="Kicker", fontName="Segoe-Bold", fontSize=9, leading=12,
                          textColor=TEAL, tracking=1.2, spaceAfter=11))
styles.add(ParagraphStyle(name="H1", fontName="Georgia-Bold", fontSize=20, leading=26,
                          textColor=NAVY, spaceBefore=2, spaceAfter=12, keepWithNext=True))
styles.add(ParagraphStyle(name="H1NoTOC", fontName="Georgia-Bold", fontSize=20, leading=26,
                          textColor=NAVY, spaceBefore=2, spaceAfter=12, keepWithNext=True))
styles.add(ParagraphStyle(name="H2", fontName="Segoe-Bold", fontSize=12.2, leading=16,
                          textColor=TEAL, spaceBefore=10, spaceAfter=6, keepWithNext=True))
styles.add(ParagraphStyle(name="H3", fontName="Segoe-Bold", fontSize=10.2, leading=14,
                          textColor=NAVY, spaceBefore=7, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name="Body", fontName="Segoe", fontSize=9.35, leading=14,
                          textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name="BodySmall", fontName="Segoe", fontSize=8.2, leading=11.2,
                          textColor=INK, spaceAfter=4))
styles.add(ParagraphStyle(name="Caption", fontName="Segoe", fontSize=8, leading=11,
                          textColor=MUTED, alignment=TA_CENTER, spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle(name="TableHead", fontName="Segoe-Bold", fontSize=8.1, leading=10.5,
                          textColor=WHITE))
styles.add(ParagraphStyle(name="TableCell", fontName="Segoe", fontSize=7.8, leading=10.3,
                          textColor=INK))
styles.add(ParagraphStyle(name="TableCellBold", fontName="Segoe-Bold", fontSize=7.8, leading=10.3,
                          textColor=INK))
styles.add(ParagraphStyle(name="CodeBlock", fontName="Courier", fontSize=7.4, leading=10,
                          textColor=colors.HexColor("#F3F7F8"), backColor=colors.HexColor("#203746"),
                          borderPadding=8, leftIndent=5, rightIndent=5, spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle(name="Callout", fontName="Segoe", fontSize=8.7, leading=12.7,
                          textColor=INK, leftIndent=0, rightIndent=0, spaceAfter=0))
styles.add(ParagraphStyle(name="CoverMeta", fontName="Segoe", fontSize=10.2, leading=17,
                          textColor=INK, spaceAfter=3))
styles.add(ParagraphStyle(name="CoverSmall", fontName="Segoe", fontSize=8.7, leading=13,
                          textColor=MUTED, spaceAfter=3))
styles.add(ParagraphStyle(name="TOC0", fontName="Segoe-Bold", fontSize=9.2, leading=14,
                          leftIndent=0, firstLineIndent=0, textColor=NAVY, spaceBefore=4))
styles.add(ParagraphStyle(name="TOC1", fontName="Segoe", fontSize=8.1, leading=11,
                          leftIndent=13, firstLineIndent=0, textColor=INK))
styles.add(ParagraphStyle(name="Note", fontName="Segoe", fontSize=8.2, leading=11.5,
                          textColor=MUTED, spaceAfter=4))


def P(text, style="Body"):
    return Paragraph(text, styles[style])


def bullets(items, small=False):
    style = "BodySmall" if small else "Body"
    return ListFlowable([ListItem(P(item, style), leftIndent=10) for item in items],
                        bulletType="bullet", start="circle", leftIndent=16,
                        bulletFontName="Segoe", bulletFontSize=6, bulletColor=TEAL,
                        spaceAfter=5)


def table(rows, widths, header=True, row_bands=True, font_style="TableCell", padd=6):
    data = []
    for r_i, row in enumerate(rows):
        converted = []
        for cell in row:
            if isinstance(cell, (Paragraph, Flowable)):
                converted.append(cell)
            else:
                converted.append(P(escape(str(cell)), "TableHead" if header and r_i == 0 else font_style))
        data.append(converted)
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), padd),
        ("RIGHTPADDING", (0, 0), (-1, -1), padd),
        ("TOPPADDING", (0, 0), (-1, -1), padd),
        ("BOTTOMPADDING", (0, 0), (-1, -1), padd),
        ("GRID", (0, 0), (-1, -1), 0.45, LINE),
    ]
    if header:
        commands.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
    if row_bands:
        for r_i in range(1 if header else 0, len(data)):
            if (r_i - (1 if header else 0)) % 2 == 1:
                commands.append(("BACKGROUND", (0, r_i), (-1, r_i), PALE))
    t.setStyle(TableStyle(commands))
    return t


def callout(text, background=PALE_BLUE, accent=TEAL, width=174 * mm):
    t = Table([[P(text, "Callout")]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), background),
        ("BOX", (0, 0), (-1, -1), 0.7, LINE),
        ("LINEBEFORE", (0, 0), (0, -1), 3, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    return t


def arrow(c, x1, y1, x2, y2, color=TEAL, dashed=False):
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(1.4)
    if dashed:
        c.setDash(3, 2)
    c.line(x1, y1, x2, y2)
    c.setDash()
    import math
    angle = math.atan2(y2 - y1, x2 - x1)
    size = 6
    p1 = (x2, y2)
    p2 = (x2 - size * math.cos(angle - 0.45), y2 - size * math.sin(angle - 0.45))
    p3 = (x2 - size * math.cos(angle + 0.45), y2 - size * math.sin(angle + 0.45))
    c.setLineWidth(0)
    c.setFillColor(color)
    c.setStrokeColor(color)
    path = c.beginPath()
    path.moveTo(*p1)
    path.lineTo(*p2)
    path.lineTo(*p3)
    path.close()
    c.drawPath(path, fill=1, stroke=0)


class ArchitectureDiagram(Flowable):
    def __init__(self, width=174 * mm, height=72 * mm):
        super().__init__()
        self.width, self.height = width, height

    def box(self, c, x, y, w, h, title, sub, fill, outline=LINE):
        c.setFillColor(fill)
        c.setStrokeColor(outline)
        c.roundRect(x, y, w, h, 5, fill=1, stroke=1)
        c.setFillColor(NAVY)
        c.setFont("Segoe-Bold", 7.7)
        c.drawCentredString(x + w / 2, y + h - 13, title)
        c.setFillColor(MUTED)
        c.setFont("Segoe", 6.7)
        c.drawCentredString(x + w / 2, y + 8, sub)

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        # Logical service blocks
        self.box(c, 3, 40, 75, 34, "API client", "Postman / caller", PALE)
        self.box(c, 101, 40, 86, 34, "API Gateway", ":8080 | /api routes", PALE_BLUE, TEAL)
        self.box(c, 228, 94, 78, 34, "Eureka", ":8761 | discovery", PALE_GOLD, GOLD)
        self.box(c, 328, 94, 78, 34, "Config Server", ":8888 | native YAML", PALE_GOLD, GOLD)
        self.box(c, 71, 0, 88, 30, "vehicule-service", ":8081 | fleet", PALE)
        self.box(c, 178, 0, 88, 30, "client-service", ":8082 | customers", PALE)
        self.box(c, 285, 0, 88, 30, "location-service", ":8083 | rentals", PALE)
        self.box(c, 392, 40, 78, 34, "Zipkin", ":9411 | optional traces", PALE_BLUE)
        arrow(c, 78, 57, 101, 57)
        # Gateway to business services
        arrow(c, 132, 40, 117, 30)
        arrow(c, 148, 40, 222, 30)
        arrow(c, 165, 40, 329, 30)
        # Discovery and configuration dependencies
        arrow(c, 270, 94, 143, 74, GOLD, True)
        arrow(c, 244, 94, 115, 30, GOLD, True)
        arrow(c, 265, 94, 222, 30, GOLD, True)
        arrow(c, 306, 111, 328, 111, GOLD, True)
        # Trace reporting from gateway and service tier
        arrow(c, 187, 57, 392, 57, TEAL, True)
        arrow(c, 373, 17, 423, 40, TEAL, True)
        c.setFillColor(MUTED)
        c.setFont("Segoe", 6.3)
        c.drawString(6, h - 9, "Solid line: request routing   |   Dashed line: discovery, configuration, or traces")


class BookingFlowDiagram(Flowable):
    def __init__(self, width=174 * mm, height=54 * mm):
        super().__init__()
        self.width, self.height = width, height

    def draw(self):
        c = self.canv
        cards = [
            ("1", "POST /api/locations", "Request enters the Gateway"),
            ("2", "location-service", "Reads client eligibility and vehicle data"),
            ("3", "Checks rules", "Prices rental and checks date overlap"),
            ("4", "201 Created", "Stores a RESERVEE rental in memory"),
        ]
        x_positions = [3, 124, 245, 366]
        card_w, card_h, y = 108, 38, 9
        for i, (num, title, sub) in enumerate(cards):
            x = x_positions[i]
            c.setFillColor(PALE_BLUE if i in (0, 3) else PALE)
            c.setStrokeColor(TEAL if i in (0, 3) else LINE)
            c.roundRect(x, y, card_w, card_h, 5, fill=1, stroke=1)
            c.setFillColor(TEAL)
            c.circle(x + 12, y + 27, 7, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont("Segoe-Bold", 7)
            c.drawCentredString(x + 12, y + 24.5, num)
            c.setFillColor(NAVY)
            c.setFont("Segoe-Bold", 7.3)
            c.drawString(x + 23, y + 25, title)
            c.setFillColor(MUTED)
            c.setFont("Segoe", 6.5)
            # wrap the explanation to two short lines
            c.drawString(x + 8, y + 13, sub[:31])
            if len(sub) > 31:
                c.drawString(x + 8, y + 5, sub[31:])
            if i < len(cards) - 1:
                arrow(c, x + card_w, y + card_h / 2, x_positions[i + 1] - 4, y + card_h / 2)


def code(text):
    escaped = escape(text).replace("\n", "<br/>").replace(" ", "&nbsp;")
    return Paragraph(escaped, styles["CodeBlock"])


def backend_screenshot(path, caption):
    image = PDFImage(str(path), lazy=0)
    image.drawWidth = 174 * mm
    image.drawHeight = image.imageHeight * image.drawWidth / image.imageWidth
    return KeepTogether([image, P(caption, "Caption"), Spacer(1, 3)])


story = []

# Cover
story += [Spacer(1, 20 * mm), P("BACKEND PROJECT REPORT", "Kicker"),
          P("DriveEasy", "TitleMain"),
          P("A Spring Boot microservice backend for vehicle rental", "TitleSub"),
          HRFlowable(width="100%", thickness=1.3, color=GOLD, spaceBefore=2, spaceAfter=14)]
cover_rows = [
    [P("Institution", "CoverSmall"), P("SESAME University - Licence in Computer Science and Multimedia", "CoverMeta")],
    [P("Module", "CoverSmall"), P("Web and Multimedia Application Development (J2EE, .NET)", "CoverMeta")],
    [P("Student", "CoverSmall"), P("Makrem Riahi", "CoverMeta")],
    [P("Group", "CoverSmall"), P("LIM3 C", "CoverMeta")],
    [P("Instructor", "CoverSmall"), P("Karim Ben Romdhane", "CoverMeta")],
    [P("Academic year", "CoverSmall"), P("2026-2027", "CoverMeta")],
    [P("Prepared", "CoverSmall"), P("26 November 2026", "CoverMeta")],
]
cover_table = Table(cover_rows, colWidths=[35 * mm, 135 * mm], hAlign="LEFT")
cover_table.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LINEBELOW", (0, 0), (-1, -2), 0.35, LINE),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 7),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
story += [cover_table, Spacer(1, 20 * mm),
          callout("This report describes the backend that was present in the local project source at the time of review. The supplied public GitHub repository was empty when checked; see the source note in the appendix.", PALE_GOLD, GOLD),
          Spacer(1, 35 * mm), P("Spring Boot 3.5  |  Spring Cloud 2025  |  Java 21", "CoverSmall"), PageBreak()]

# Executive summary and contents
story += [P("EXECUTIVE SUMMARY", "Kicker"), P("A compact backend with clear service boundaries", "H1"),
          P("DriveEasy is a vehicle-rental platform organized as six Spring Boot applications: a service registry, a Config Server, three business services, and an API Gateway. Vehicle and customer records are stored in memory. The location service coordinates customer eligibility, vehicle lookup, pricing, booking, departure, return, cancellation, and summary statistics.", "Body"),
          P("The code demonstrates the basic Spring Cloud microservice pattern, but the implementation is intentionally compact. Business rules sit mostly in REST controllers, the service-level data is not persistent, and the three JUnit tests cover only selected rental behaviors. The implementation also has important gaps: the vehicle availability endpoint ignores date filters, the license check only checks validity as of today, and the statistics do not calculate fleet occupancy.", "Body"),
          callout("Review basis: local Java source, Maven configuration, YAML configuration, README, and committed JUnit tests. No Postman test results are claimed because no request collection or assertion report was present in the reviewed source.", PALE_BLUE, TEAL),
          P("Report contents", "H2")]
toc = TableOfContents()
toc.levelStyles = [styles["TOC0"], styles["TOC1"]]
toc.dotsMinLevel = 0
story += [toc, PageBreak()]

# 1 Introduction
story += [P("1. Introduction and context", "H1"),
          P("1.1 Project context", "H2"),
          P("A rental agency needs a small system to manage its fleet, customers, and rental lifecycle. DriveEasy separates these responsibilities into independently started Spring Boot services and exposes them behind a single gateway. Postman or another HTTP client can call the Gateway, while the services communicate with one another by service name through Eureka.", "Body"),
          P("1.2 Problem addressed", "H2"),
          P("The system must coordinate information owned by different business areas. A rental request depends on customer eligibility and the selected vehicle. The backend therefore needs to combine data from the client and vehicle services before it creates a rental. In this project, the location service performs that coordination with synchronous HTTP calls.", "Body"),
          P("1.3 Objectives", "H2"),
          bullets([
              "Manage vehicle records and their current status.",
              "Maintain customer details and evaluate basic rental eligibility.",
              "Create and track reservations through departure, return, and cancellation.",
              "Estimate rental price, apply loyalty discounts, and calculate late-return penalties.",
              "Expose the services through a common REST entry point and support service discovery.",
              "Keep configuration centralized and make tracing available for local development.",
          ]),
          P("1.4 Scope and assumptions", "H2"),
          P("The reviewed backend has no database, authentication, payment integration, or durable message queue. The application uses local seed records for vehicles and clients. All data held by the repositories and the location controller is lost when the corresponding service restarts. The implementation is therefore suited to a local academic demonstration, not persistent production use.", "Body"),
          callout("Terminology note: the source packages use French names such as vehicule-service and location-service. This report uses English descriptions while preserving the exact service names and API paths found in code.", PALE_GOLD, GOLD)]

# 2 requirements and model
story += [PageBreak(), P("2. Analysis and design", "H1"),
          P("2.1 Main actor and system roles", "H2"),
          P("The human actor is an agency operator or client application calling the REST API. The location service acts as an internal coordinator: it asks client-service for eligibility, asks vehicule-service for vehicle details and status, and stores the resulting rental.", "Body"),
          P("2.2 Functional capabilities present in the code", "H2")]
req_rows = [
    ["Capability", "Backend implementation"],
    ["Vehicle catalogue", "List, filter by fuel/status/maximum daily price, read by ID, create, update, delete, and change status."],
    ["Customer management", "Search by a text query, read by ID, create, update, delete, check eligibility, and update category."],
    ["Rental workflow", "Quote, create a reservation, list with filters, fetch an enriched detail, depart, return, cancel, and read summary statistics."],
    ["Service routing", "Gateway routes /api/vehicules, /api/clients, and /api/locations to Eureka service names."],
    ["Observability", "Actuator health/info endpoints are exposed; tracing properties target Zipkin at port 9411."],
]
story += [table(req_rows, [38 * mm, 136 * mm]), P("2.3 Domain model", "H2"),
          P("Each service owns its own record type. Cross-service associations are represented by numeric identifiers rather than shared Java classes. This keeps the Java modules separate, although it means the location service must make remote calls to build a full rental detail.", "Body")]
model_rows = [
    ["Record", "Representative fields"],
    ["Vehicule", "id, immatriculation, marque, modele, annee, carburant, boite, nbPlaces, kilometrage, prixJournalier, statut, imageUrl"],
    ["Client", "id, cin, nom, prenom, dateNaissance, email, numeroPermis, dateExpirationPermis, categorieClient, dateInscription"],
    ["Location", "id, clientId, vehiculeId, dateDebut, dateFinPrevue, dateRetourEffectif, kmDepart, kmRetour, prixJournalierApplique, montantTotal, penalite, statut"],
]
story += [table(model_rows, [31 * mm, 143 * mm]), P("2.4 Technical stack", "H2"),
          P("The parent Maven project targets Java 21, imports Spring Boot 3.5.16 and Spring Cloud 2025.0.3 dependency management, and builds six modules. The code uses Spring Web for REST controllers, Eureka for discovery, Spring Cloud Config, Spring Cloud Gateway, LoadBalancer-aware RestTemplate calls, and Actuator/Tracing properties.", "Body"),
          callout("The code review did not find separate domain-service classes or validated request DTOs. The controllers currently combine HTTP mapping, validation, business rules, and calls to in-memory storage or other services.", PALE_GOLD, GOLD)]

# 3 architecture
story += [PageBreak(), P("3. Global architecture", "H1"),
          P("The gateway is the public backend entry point. It strips the /api prefix, resolves the destination from Eureka, and forwards the request to the selected business service. Each application has a local port default; the Config Server provides the service-specific configuration from config-repo.", "Body"),
          ArchitectureDiagram(), P("Figure 1. DriveEasy backend components and the main communication relationships.", "Caption"),
          P("3.1 Components and local ports", "H2")]
component_rows = [
    ["Component", "Port", "Responsibility"],
    ["service-registry", "8761", "Eureka directory for registered service instances."],
    ["config-server", "8888", "Serves native YAML configuration from config-server/config-repo."],
    ["vehicule-service", "8081", "Vehicle records, filters, and current status."],
    ["client-service", "8082", "Customer records, eligibility, and loyalty category."],
    ["location-service", "8083", "Rental lifecycle, pricing, statistics, and service orchestration."],
    ["api-gateway", "8080", "Entry point and load-balanced route forwarding."],
    ["Zipkin (optional)", "9411", "Receives trace spans when Docker and the Zipkin container are available."],
]
story += [table(component_rows, [39 * mm, 17 * mm, 118 * mm]),
          KeepTogether([P("3.2 Booking request flow", "H2"), BookingFlowDiagram(), P("Figure 2. Reservation flow as implemented in LocationController.", "Caption")]),
          P("At reservation time, location-service checks the overlap against its own in-memory locations. It does not mark the vehicle as rented until the departure endpoint. Consequently, vehicule-service can still report the vehicle as DISPONIBLE while a future reservation exists; date-aware availability must be enforced by the rental service or added to the vehicle service.", "Body"),
          P("3.3 Configuration and routing", "H2"),
          P("The Config Server runs with the native profile and reads file:./config-server/config-repo. Each business service declares its application name and an optional Config Server import, and keeps a local server-port default. The Gateway defines three lb:// routes and serves as the single HTTP entry point for API clients.", "Body")]

# 4 implementation foundation
story += [PageBreak(), P("4. Backend implementation", "H1"),
          P("4.1 Service registry, Config Server, and Gateway", "H2"),
          P("service-registry is a Spring Boot application annotated with @EnableEurekaServer. It does not register with itself or fetch its own registry. The other services publish their names and can be resolved without hard-coded service IP addresses.", "Body"),
          P("config-server is annotated with @EnableConfigServer and uses the native profile. Its YAML files define the port, Eureka address, registry refresh interval, cache behavior, Actuator exposure, and Zipkin endpoint/sampling settings. The business-specific rules remain in Java code rather than being externalized as configuration properties.", "Body"),
          P("api-gateway is intentionally thin: its main class starts Spring Boot, while its application YAML defines the routing, load balancing, and tracing settings. It is configured as the only public backend API entry point.", "Body"),
          P("4.2 Vehicle service", "H2"),
          P("VehiculeController maps REST operations onto VehiculeRepository. The repository stores records in a ConcurrentHashMap, allocates IDs with AtomicLong, sorts list results by ID, and seeds four example vehicles. Duplicate registration numbers return HTTP 409. The controller validates a small set of required fields and positive price, and blocks deletion only when status is LOUE.", "Body"),
          code("@GetMapping(\"/disponibles\")\npublic List<Vehicule> disponibles(\n    @RequestParam(name=\"dateDebut\", required=false) LocalDate dateDebut,\n    @RequestParam(name=\"dateFin\", required=false) LocalDate dateFin) {\n  return all(null, \"DISPONIBLE\", null);\n}"),
          P("The endpoint signature accepts a date range, but the method currently ignores both parameters and filters only by status. Its name therefore promises more than the implementation provides. A vehicle with a future booking can still appear in this list.", "Body"),
          P("4.3 Client service", "H2"),
          P("ClientRepository uses an in-memory ConcurrentHashMap and seeds three customers. ClientController supports text search across name, CIN, and email; CRUD operations; eligibility; and a category update. It rejects duplicate CIN, email, or driving-licence number with 409.", "Body"),
          P("Eligibility is calculated as age >= 21 plus a licence expiry date that is not before today. The endpoint does not accept the planned rental end date, so it cannot verify that the licence remains valid through the rental period. Customer deletion also does not check whether active rentals refer to that customer.", "Body")]

# 4.4 location service
story += [PageBreak(), P("4.4 Rental service and business rules", "H2"),
          P("LocationController keeps rental records in a ConcurrentHashMap and owns the rental lifecycle. The Reservation request contains clientId, vehiculeId, dateDebut, and dateFin. On creation, it calls client-service for eligibility, calls vehicule-service for the selected vehicle, checks that the vehicle is currently DISPONIBLE, checks overlapping non-cancelled rental periods, creates a RESERVEE record, and returns HTTP 201.", "Body"),
          P("Simulation and pricing", "H3"),
          P("The simulation endpoint uses the selected vehicle's daily price and the customer's category. It computes a minimum of one day, then applies a discount of 10% for VIP, 5% for FIDELE, or zero for STANDARD. The current source does not apply a vehicle-category multiplier. For example, a 100.00 daily price for three days with a FIDELE customer yields 285.00.", "Body"),
          P("Departure, return, and cancellation", "H3"),
          P("Departure is accepted only from RESERVEE. It changes the vehicle status to LOUE through a PATCH request and records EN_COURS with the start mileage (defaulting to zero when omitted). Return is accepted only from EN_COURS, rejects a return mileage lower than the starting mileage, calculates late days from the planned end date to today, and applies a penalty equal to 1.5 times the applied daily price times late days. It then marks the vehicle DISPONIBLE, completes the rental, and upgrades the client at the 5th or 15th completed rental. Cancellation is allowed only from RESERVEE and changes the status to ANNULEE.", "Body"),
          P("Statistics", "H3"),
          P("The statistics endpoint returns completed-rental revenue, counts of active and total locations, and a map of rental counts by vehicle ID. It does not calculate the fleet occupancy rate. The current top-vehicle map counts every location, including cancelled reservations, so it is not a completed-rentals-only ranking.", "Body"),
          callout("Consistency risk: the booking is saved only in location-service; vehicle-service does not receive a date reservation. At return, the rental map is updated before the vehicle PATCH. A remote-service failure can therefore leave the services with different states.", PALE_RED, colors.HexColor("#A94442")),
          P("4.5 REST API overview", "H2")]
api_rows = [
    ["Service", "Method and path (through Gateway)", "Purpose"],
    ["Vehicles", "GET /api/vehicules", "List/filter by carburant, statut, prixMax."],
    ["Vehicles", "GET /api/vehicules/disponibles?dateDebut=&dateFin=", "List currently DISPONIBLE vehicles; dates are currently ignored."],
    ["Vehicles", "GET, POST /api/vehicules; GET, PUT, DELETE /api/vehicules/{id}", "Read/create/update/delete vehicle records."],
    ["Vehicles", "PATCH /api/vehicules/{id}/statut", "Change status to DISPONIBLE, LOUE, or MAINTENANCE."],
    ["Clients", "GET /api/clients?q=; GET/POST /api/clients", "Search, read, and create customers."],
    ["Clients", "PUT/DELETE /api/clients/{id}; GET /api/clients/{id}/eligibilite", "Update/delete and evaluate eligibility."],
    ["Clients", "PATCH /api/clients/{id}/categorie", "Set STANDARD, FIDELE, or VIP."],
    ["Rentals", "GET /api/locations; GET /api/locations/{id}", "Filter list and fetch a rental with remote customer/vehicle detail."],
    ["Rentals", "POST /api/locations/simulation; POST /api/locations", "Quote or create a reservation."],
    ["Rentals", "PATCH /api/locations/{id}/depart|retour|annulation", "Advance the rental lifecycle."],
    ["Rentals", "GET /api/locations/statistiques", "Return revenue and simple rental counts."],
]
story += [table(api_rows, [24 * mm, 84 * mm, 66 * mm], font_style="BodySmall"),
          P("4.6 Error handling", "H2"),
          P("Controllers use ResponseStatusException for missing IDs (404), invalid values (400), and conflicts such as duplicate identifiers or invalid state transitions (409). Creation endpoints use 201, and delete endpoints use 204. The project does not define a shared @RestControllerAdvice response format. Exceptions from remote services are not explicitly translated into a stable service-unavailable response, and the public error shape may therefore vary by failure type.", "Body")]

# 5 Testing
story += [PageBreak(), P("5. Testing and quality review", "H1"),
          P("5.1 Tests present in the repository", "H2"),
          P("The backend test suite contains one JUnit 5 test class, LocationControllerTest, with three unit tests. It mocks RestTemplate and focuses on the rental controller:", "Body"),
          bullets([
              "A reservation with missing fields returns HTTP 400 without making remote calls.",
              "A three-day FIDELE quote at 100.00 per day applies the 5% discount and returns 285.00.",
              "Two overlapping bookings for the same vehicle cause the second booking to return HTTP 409.",
          ]),
          callout("The latest recorded backend test run in this workspace reported 3 tests, 0 failures, and 0 errors. This report does not claim broad integration coverage: there are no committed tests for vehicle CRUD, customer eligibility, gateway routing, remote-service failure handling, or return/cancellation flows.", PALE_BLUE, TEAL),
          P("5.2 Review of implementation quality", "H2")]
quality_rows = [
    ["Area", "Observed strengths", "Limit or risk"],
    ["Service separation", "Six Spring Boot modules; each business service has its own record and storage.", "Controllers contain domain logic; no separate service layer or shared validation DTOs."],
    ["Data storage", "ConcurrentHashMap and AtomicLong are simple and thread-safe for local demos.", "Data resets on restart; cross-service integrity is not durable."],
    ["Validation", "Duplicate keys and key state transitions are checked; bad rental date ranges return 400.", "Several field constraints and date semantics are not validated; licence check ignores rental end."],
    ["Availability", "Rental creation detects overlapping dates inside location-service.", "Vehicle availability endpoint ignores dates; future reservations do not update vehicle status."],
    ["Pricing", "Loyalty discount and late penalty are implemented with BigDecimal.", "Vehicle-category multiplier is absent; pricing rules are hard-coded."],
    ["Observability", "Eureka, Actuator, and tracing properties are configured.", "Zipkin requires a working Docker engine; no test or production telemetry proof included."],
]
story += [table(quality_rows, [29 * mm, 71 * mm, 74 * mm], font_style="BodySmall"),
          P("5.3 Reproducibility and repository status", "H2"),
          P("The provided GitHub URL resolved to an empty repository at the time this report was prepared. The source findings therefore come from the local project folder. Before presenting this report as a GitHub-based code review, the matching backend files should be pushed to the repository and the branch checked again.", "Body"),
          P("Public repository: <link href=\"https://github.com/makremriahibusiness-commits/EasyDriveBackend\" color=\"#167C80\">github.com/makremriahibusiness-commits/EasyDriveBackend</link>", "BodySmall")]

# 6 conclusion and recommendations
story += [PageBreak(), P("6. Conclusion and perspectives", "H1"),
          P("6.1 Conclusion", "H2"),
          P("DriveEasy provides a runnable microservice foundation for a vehicle-rental workflow. It demonstrates service discovery, centralized configuration, a gateway entry point, separate vehicle/client/rental responsibilities, in-memory storage, synchronous service calls, and basic lifecycle and pricing rules. The current code is best described as an academic prototype: it has useful end-to-end structure but limited automated coverage and several incomplete business guarantees.", "Body"),
          P("6.2 Recommended improvements", "H2"),
          bullets([
              "Move business rules from controllers into dedicated service classes and validate request DTOs with Bean Validation.",
              "Make availability date-aware in vehicule-service and coordinate reservations atomically so a future booking cannot be deleted or reported as free.",
              "Pass the rental end date into the customer eligibility check and verify that the driving licence covers the entire rental period.",
              "Confirm the assignment's pricing formula and implement vehicle-category factors, if required, alongside the existing loyalty discount.",
              "Rework return handling so remote vehicle updates and local rental state cannot silently diverge; add explicit timeouts and remote-error mapping.",
              "Make statistics exclude cancelled rentals where appropriate and add fleet occupancy if it is part of the specification.",
              "Add tests for each business service, error path, lifecycle transition, gateway route, and multi-service booking flow.",
              "If persistence is allowed, store data in a database; if the assignment prohibits it, clearly document that restarting a service resets its data.",
              "Add authentication and stricter CORS before exposing the API beyond a trusted local classroom environment.",
              "Push the backend source to the provided GitHub repository and include a reproducible API test collection or CI test report.",
          ]),
          callout("Current environment note: Zipkin is optional. Docker must be healthy before the Zipkin Compose service can start; the Java backend can still be developed and tested without trace collection.", PALE_GOLD, GOLD)]

# Appendices
story += [PageBreak(), P("Appendices", "H1"), P("Appendix A. Local backend startup", "H2"),
          P("Run each command in its own PowerShell terminal from the project root. Set JAVA_HOME for each terminal if it is not already configured. Start the registry and Config Server before the business services; start the Gateway after the business services have had time to register.", "Body"),
          code("$env:JAVA_HOME = 'C:\\Program Files\\Java\\jdk-25.0.5'\nmvn -pl service-registry spring-boot:run\nmvn -pl config-server spring-boot:run\nmvn -pl vehicule-service spring-boot:run\nmvn -pl client-service spring-boot:run\nmvn -pl location-service spring-boot:run\nmvn -pl api-gateway spring-boot:run"),
          P("Local endpoints: Gateway http://localhost:8080; Eureka http://localhost:8761; Config Server http://localhost:8888; vehicle service http://localhost:8081; client service http://localhost:8082; location service http://localhost:8083. Zipkin uses http://localhost:9411 when Docker is available.", "BodySmall"),
          P("Appendix B. Example booking request", "H2"),
          code("POST http://localhost:8080/api/locations\nContent-Type: application/json\n\n{\n  \"clientId\": 1,\n  \"vehiculeId\": 1,\n  \"dateDebut\": \"2026-12-01\",\n  \"dateFin\": \"2026-12-04\"\n}"),
          P("A successful request creates a reservation with status RESERVEE and returns HTTP 201. The exact result depends on current seed data, current dates, customer eligibility, and vehicle status.", "BodySmall"),
          P("Appendix C. Sources and review method", "H2"),
          bullets([
              "Local project files: root pom.xml, README.md, service source files, service application YAML, Config Server config-repo YAML, and LocationControllerTest.",
              "Reference formatting model: DriveEasy-Report-Backend-Mrabet.pdf, supplied by the student. Its names, test counts, and implementation claims were not copied when they differed from the reviewed source.",
              "GitHub link supplied for this report: repository was empty when checked on 26 November 2026.",
          ], small=True),
          PageBreak(), P("Appendix D. Backend API screenshots", "H1NoTOC"),
          P("The screenshots below show live JSON responses captured directly from the local Spring Boot services on 26 November 2026.", "BodySmall"),
          backend_screenshot(ROOT / "explaining" / "screenshots" / "vehicle-detail-report.png",
                             "Figure D1. GET /vehicules/1 returns one vehicle record from vehicule-service (port 8081)."),
          backend_screenshot(ROOT / "explaining" / "screenshots" / "client-eligibility-report.png",
                             "Figure D2. GET /clients/1/eligibilite returns the customer's age, category, licence status, and eligibility result (port 8082)."),
          backend_screenshot(ROOT / "explaining" / "screenshots" / "rental-statistics-report.png",
                             "Figure D3. GET /locations/statistiques returns the summary from location-service (port 8083). The counters are zero because no rentals existed at capture time."),
          Spacer(1, 6), HRFlowable(width="100%", thickness=0.8, color=LINE),
          Spacer(1, 6), P("End of report", "Caption")]


doc = ReportDoc(str(OUTPUT), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                topMargin=24 * mm, bottomMargin=21 * mm,
                title="DriveEasy Backend Project Report - Makrem Riahi",
                author="Makrem Riahi", subject="Backend microservice project report")
doc.multiBuild(story)
print(OUTPUT)
print(f"bytes={OUTPUT.stat().st_size}")
