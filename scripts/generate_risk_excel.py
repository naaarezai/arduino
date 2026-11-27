"""
Generates a professional Excel workbook for the 6-DOF Robot Arm Digital Twin Risk Assessment Matrix.
"""
import os
from pathlib import Path
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

WORKSPACE_ROOT = Path(r"c:\Users\nasra\Downloads\Arduino")
OUTPUT_EXCEL = WORKSPACE_ROOT / "riskienhallintamatriisi.xlsx"
ARTIFACT_EXCEL = Path(r"C:\Users\nasra\.gemini\antigravity\brain\894916cf-4bf5-4eb0-adfc-eb2363913243\riskienhallintamatriisi.xlsx")

def create_risk_excel():
    wb = openpyxl.Workbook()

    # -------------------------------------------------------------
    # SHEET 1: Riskienhallinta
    # -------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "Riskienhallintamatriisi"
    ws1.views.sheetView[0].showGridLines = True

    # Palette
    c_navy = "0F172A"
    c_blue_header = "1E293B"
    c_white = "FFFFFF"
    c_light_gray = "F8FAFC"
    c_border = "CBD5E1"
    
    # Risk fills
    fill_green = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid") # Low
    font_green = Font(name="Segoe UI", size=10, bold=True, color="166534")
    
    fill_yellow = PatternFill(start_color="FEF9C3", end_color="FEF9C3", fill_type="solid") # Medium
    font_yellow = Font(name="Segoe UI", size=10, bold=True, color="854D0E")

    fill_red = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid") # High
    font_red = Font(name="Segoe UI", size=10, bold=True, color="991B1B")

    thin_border = Border(
        left=Side(style='thin', color=c_border),
        right=Side(style='thin', color=c_border),
        top=Side(style='thin', color=c_border),
        bottom=Side(style='thin', color=c_border)
    )

    # 1. Title Banner
    ws1.merge_cells("A1:J1")
    title_cell = ws1["A1"]
    title_cell.value = "ROBOT OLP STUDIO & DIGITAL TWIN — RISKIENHALLINTAMATRIISI"
    title_cell.font = Font(name="Segoe UI", size=14, bold=True, color=c_white)
    title_cell.fill = PatternFill(start_color=c_navy, end_color=c_navy, fill_type="solid")
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 36

    ws1.merge_cells("A2:J2")
    sub_cell = ws1["A2"]
    sub_cell.value = "6-DOF Nivelvarsirobotti, Kinematiikka, S-Curve -liikeprofiili & Laitteistoturvallisuus | Marraskuu 2026"
    sub_cell.font = Font(name="Segoe UI", size=9.5, italic=True, color="94A3B8")
    sub_cell.fill = PatternFill(start_color=c_navy, end_color=c_navy, fill_type="solid")
    sub_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[2].height = 20

    ws1.row_dimensions[3].height = 10 # Blank spacer

    # 2. Header Row
    headers = [
        "ID",
        "Riski / Häiriötilanne",
        "Kategoria",
        "Todennäköisyys\n(P, 1–5)",
        "Vaikutus\n(V, 1–5)",
        "Riskitaso\n(P × V)",
        "Riskiluokitus",
        "Ennaltaehkäisevät toimet (Ennen tapahtumaa)",
        "Korjaavat toimet (Jos riski toteutuu)",
        "Vastuu / Seuranta"
    ]

    ws1.row_dimensions[4].height = 32
    for col_idx, h in enumerate(headers, 1):
        cell = ws1.cell(row=4, column=col_idx, value=h)
        cell.font = Font(name="Segoe UI", size=10, bold=True, color=c_white)
        cell.fill = PatternFill(start_color=c_blue_header, end_color=c_blue_header, fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border

    # 3. Data Rows
    risks_data = [
        (
            "R01",
            "Fyysinen törmäys työpöytään, esteeseen tai robotin itsetörmäys",
            "Mekaniikka & Liikeradat",
            3,
            4,
            "Liikeratojen pakollinen ennakkotestaus 3D Digital Twin -simulaatiossa, automaattinen AABB-törmäystarkastus ja dynaaminen turvakorkeus (Z_safe) laviointivelhossa.",
            "Välitön HÄTÄ-SEIS (Esc) -pysäytys, virransyötön katkaisu servoilta, mekaanisen kunnon tarkastus ja paluu turvalliseen koti-asentoon (Home Pose).",
            "Ohjelmoija / Operaattori"
        ),
        (
            "R02",
            "Tiedonsiirtoyhteyden katkeaminen (Bluetooth BLE tai USB) kesken ajon",
            "Tiedonsiirto & Väylä",
            3,
            3,
            "Arduinon ohjelmistollinen watchdog / aikakatkaisun turvarutiini, laadukas suojattu USB-kaapeli tai häiriötön BLE-yhteys lyhyellä lähetysetäisyydellä.",
            "Arduino pysäyttää servot välittömästi nykyiseen asentoon estäen heilahdukset. Yhteyden uudelleenskannaus Digital Twinin 'Layout & Connections' -paneelista.",
            "Järjestelmäintegraattori"
        ),
        (
            "R03",
            "Servomoottorien ylikuormitus, virranpuute tai ylikuumeneminen",
            "Sähkö & Teho",
            3,
            3,
            "Erillinen riittävä teholähde (5V / 4–6A) servoille (ei virransyöttöä pelkästä Arduinosta), S-Curve -pehmennysrampit virtapiikkien estämiseksi (accelStep = 0.015).",
            "Servojen ajaminen kuormattomaan lepoasentoon (Ready/Home), jäähdytystauko, teholähteen jännitteen ja servokohtaisen virrankulutuksen tarkistus mittarilla.",
            "Laitteistovastaava"
        ),
        (
            "R04",
            "Käyttäjän puristumis- tai satuttamistapaturma (Koneturvallisuus)",
            "Työturvallisuus",
            2,
            3,
            "Turvaetäisyyden noudattaminen solun ollessa aktiivinen, alhaiset maksiminopeudet (25 % – 50 %) opetusvaiheessa ja näppäimistön Hätä-Seis (Esc) aina käden ulottuvilla.",
            "Välitön hätäpysäytys (Esc), kouran vapauttaminen, tarvittavat ensiaputoimet ja tapaturman juurisyyn analysointi ennen solun uudelleenkäynnistystä.",
            "Työsuojelu / Kaikki"
        ),
        (
            "R05",
            "Kinematiikan singulaarisuus tai ulottuvuusrajan ylitys (IK Failure)",
            "Kinematiikka & Ohjelmisto",
            2,
            3,
            "Kinematiikkamoottorin rajaprojisointi (Reach Envelope R ≈ 380 mm), ohjelmistolliset nivelrajat (0° – 180°) ja IK-solverin varoitukset ennen käskyn tallennusta.",
            "Ohjelma hylkää virheellisen liikekäskyn ja antaa varoitusdialogin; siirretään tavoitepistettä saavutettavalle alueelle 3D Gizmolla tai karteesisella käsiajolla.",
            "Ohjelmoija"
        ),
        (
            "R06",
            "Python-riippuvuuksien tai ympäristön asennusvirhe käyttäjän koneella",
            "Käyttöönotto & IT",
            3,
            2,
            "Valmis requirements.txt -tiedosto, yhden klikkauksen run_digital_twin.bat -käynnistin ja selkeät kayttoonotto_ohje.pdf -ohjeet.",
            "Pythonin PATH-ympäristömuuttujan korjaus, virtuaaliympäristön (venv) luominen ja puuttuvien kirjastojen asennus komennolla 'pip install -r requirements.txt'.",
            "Käyttäjätuki"
        ),
        (
            "R07",
            "Servojen nollapisteen tai linkuston ryömintä (Mekaaninen epätarkkuus)",
            "Mekaniikka & Kalibrointi",
            3,
            2,
            "Säännöllinen nollapisteen tarkastus Digital Twinin kalibrointityökalulla, trim-arvojen pysyvä tallennus calibration.json -profiiliin ja ruuviliitosten kiristys.",
            "Kalibrointidialogin avaaminen (Hardware Zero-Offset & Trim Calibration), nollapisteen nopea hienosäätö (Trim ±30°) ja arvojen tallennus ohjainkortille.",
            "Mekatroniikka-asentaja"
        ),
        (
            "R08",
            "Projektitiedostojen tai ohjelmoitujen liikeratojen katoaminen",
            "Tiedonhallinta",
            1,
            4,
            "Git-versionhallinnan käyttö (origin/main), JSON-ohjelmarakenteen automaattinen validointi ja säännöllinen tallennus (Ctrl + S).",
            "Projektin palautus automaattisesta varmuuskopiosta tai aiemmasta Git-commitista.",
            "Ohjelmoija"
        )
    ]

    start_row = 5
    for idx, r in enumerate(risks_data):
        row_num = start_row + idx
        ws1.row_dimensions[row_num].height = 42

        # ID
        cell_id = ws1.cell(row=row_num, column=1, value=r[0])
        cell_id.alignment = Alignment(horizontal="center", vertical="center")
        cell_id.font = Font(name="Segoe UI", size=10, bold=True, color="334155")
        cell_id.border = thin_border

        # Name
        cell_name = ws1.cell(row=row_num, column=2, value=r[1])
        cell_name.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        cell_name.font = Font(name="Segoe UI", size=9.5, bold=True, color="0F172A")
        cell_name.border = thin_border

        # Category
        cell_cat = ws1.cell(row=row_num, column=3, value=r[2])
        cell_cat.alignment = Alignment(horizontal="center", vertical="center")
        cell_cat.font = Font(name="Segoe UI", size=9, color="475569")
        cell_cat.border = thin_border

        # P
        cell_p = ws1.cell(row=row_num, column=4, value=r[3])
        cell_p.alignment = Alignment(horizontal="center", vertical="center")
        cell_p.font = Font(name="Segoe UI", size=11, bold=True)
        cell_p.border = thin_border

        # V
        cell_v = ws1.cell(row=row_num, column=5, value=r[4])
        cell_v.alignment = Alignment(horizontal="center", vertical="center")
        cell_v.font = Font(name="Segoe UI", size=11, bold=True)
        cell_v.border = thin_border

        # PxV (Formula)
        cell_pxv = ws1.cell(row=row_num, column=6, value=f"=D{row_num}*E{row_num}")
        cell_pxv.alignment = Alignment(horizontal="center", vertical="center")
        cell_pxv.font = Font(name="Segoe UI", size=12, bold=True)
        cell_pxv.border = thin_border

        # Luokitus (Formula)
        cell_class = ws1.cell(row=row_num, column=7, value=f'=IF(F{row_num}>=15,"KORKEA",IF(F{row_num}>=7,"KOHTALAINEN","MATALA"))')
        cell_class.alignment = Alignment(horizontal="center", vertical="center")
        cell_class.border = thin_border

        # Color styling based on initial P*V value
        score = r[3] * r[4]
        if score >= 15:
            cell_pxv.fill = fill_red
            cell_pxv.font = font_red
            cell_class.fill = fill_red
            cell_class.font = font_red
        elif score >= 7:
            cell_pxv.fill = fill_yellow
            cell_pxv.font = font_yellow
            cell_class.fill = fill_yellow
            cell_class.font = font_yellow
        else:
            cell_pxv.fill = fill_green
            cell_pxv.font = font_green
            cell_class.fill = fill_green
            cell_class.font = font_green

        # Prevention
        cell_prev = ws1.cell(row=row_num, column=8, value=r[5])
        cell_prev.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        cell_prev.font = Font(name="Segoe UI", size=9, color="1E293B")
        cell_prev.border = thin_border

        # Contingency
        cell_cont = ws1.cell(row=row_num, column=9, value=r[6])
        cell_cont.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        cell_cont.font = Font(name="Segoe UI", size=9, color="1E293B")
        cell_cont.border = thin_border

        # Responsible
        cell_resp = ws1.cell(row=row_num, column=10, value=r[7])
        cell_resp.alignment = Alignment(horizontal="center", vertical="center")
        cell_resp.font = Font(name="Segoe UI", size=9, color="475569")
        cell_resp.border = thin_border

    # 4. Summary KPI Box below table
    sum_row = start_row + len(risks_data) + 1
    ws1.cell(row=sum_row, column=2, value="Yhteenveto & Keskiarvot:").font = Font(name="Segoe UI", size=10, bold=True, color="0F172A")
    
    ws1.cell(row=sum_row, column=4, value=f"=AVERAGE(D5:D{sum_row-2})").number_format = "0.0"
    ws1.cell(row=sum_row, column=4).font = Font(name="Segoe UI", size=10, bold=True)
    ws1.cell(row=sum_row, column=4).alignment = Alignment(horizontal="center")

    ws1.cell(row=sum_row, column=5, value=f"=AVERAGE(E5:E{sum_row-2})").number_format = "0.0"
    ws1.cell(row=sum_row, column=5).font = Font(name="Segoe UI", size=10, bold=True)
    ws1.cell(row=sum_row, column=5).alignment = Alignment(horizontal="center")

    ws1.cell(row=sum_row, column=6, value=f"=AVERAGE(F5:F{sum_row-2})").number_format = "0.0"
    ws1.cell(row=sum_row, column=6).font = Font(name="Segoe UI", size=11, bold=True, color="007ACC")
    ws1.cell(row=sum_row, column=6).alignment = Alignment(horizontal="center")

    # Column widths
    col_widths = {
        "A": 8,   # ID
        "B": 32,  # Riski
        "C": 18,  # Kategoria
        "D": 15,  # P
        "E": 15,  # V
        "F": 14,  # PxV
        "G": 16,  # Luokitus
        "H": 46,  # Ennaltaehkäisevät
        "I": 46,  # Korjaavat
        "J": 20   # Vastuu
    }
    for col_letter, width in col_widths.items():
        ws1.column_dimensions[col_letter].width = width

    # -------------------------------------------------------------
    # SHEET 2: Asteikko & Matriisi (Matrix Guide)
    # -------------------------------------------------------------
    ws2 = wb.create_sheet(title="Arviointiasteikko & Ohje")
    ws2.views.sheetView[0].showGridLines = True

    # Title
    ws2.merge_cells("A1:E1")
    t2 = ws2["A1"]
    t2.value = "RISKINARVIOINNIN ASTEIKOT JA MATRIISIMALLI"
    t2.font = Font(name="Segoe UI", size=13, bold=True, color=c_white)
    t2.fill = PatternFill(start_color=c_navy, end_color=c_navy, fill_type="solid")
    t2.alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 30

    # Scale Table P
    ws2.cell(row=3, column=1, value="Todennäköisyys (P)").font = Font(name="Segoe UI", size=11, bold=True, color="0F172A")
    p_desc = [
        (1, "Hyvin epätodennäköinen", "Esiintyy harvemmin kuin kerran vuodessa (< 5 %)"),
        (2, "Epätodennäköinen", "Voi esiintyä poikkeustilanteissa (5–20 %)"),
        (3, "Mahdollinen", "Voi esiintyä normaalikäytössä ajoittain (20–50 %)"),
        (4, "Todennäköinen", "Esiintyy toistuvasti ilman suojauksia (50–80 %)"),
        (5, "Erittäin todennäköinen", "Esiintyy lähes varmasti tai jatkuvasti (> 80 %)")
    ]
    for r_idx, (val, name, desc) in enumerate(p_desc, 4):
        ws2.cell(row=r_idx, column=1, value=val).alignment = Alignment(horizontal="center")
        ws2.cell(row=r_idx, column=2, value=name).font = Font(bold=True)
        ws2.cell(row=r_idx, column=3, value=desc)

    # Scale Table V
    ws2.cell(row=10, column=1, value="Vaikutus (V)").font = Font(name="Segoe UI", size=11, bold=True, color="0F172A")
    v_desc = [
        (1, "Merkityksetön", "Ei vaikuta toimintaan, kosmeettinen tai mitätön viive"),
        (2, "Vähäinen", "Lyhyt käyttökatko, helposti ohjelmallisesti kuitattavissa"),
        (3, "Kohtalainen", "Liikkeen keskeytyminen, servon lämpeneminen, osittainen häiriö"),
        (4, "Vakava", "Mekaaninen törmäysvaurio, servon rikkoutuminen, pitkä käyttökatko"),
        (5, "Kriittinen", "Vakava henkilövahinko tai solun mekaaninen täystuho")
    ]
    for r_idx, (val, name, desc) in enumerate(v_desc, 11):
        ws2.cell(row=r_idx, column=1, value=val).alignment = Alignment(horizontal="center")
        ws2.cell(row=r_idx, column=2, value=name).font = Font(bold=True)
        ws2.cell(row=r_idx, column=3, value=desc)

    # Risk Levels Table
    ws2.cell(row=17, column=1, value="Riskitasot (P × V)").font = Font(name="Segoe UI", size=11, bold=True, color="0F172A")
    levels = [
        ("1 – 6", "MATALA RISKI", "Vihreä", "Hyväksyttävä riski. Normaali laitteistovalvonta ja simulaatio riittävät.", fill_green, font_green),
        ("7 – 14", "KOHTALAINEN RISKI", "Keltainen", "Vaatii ennaltaehkäiseviä suojatoimia, varoituksia ja simulaatiotarkistusta.", fill_yellow, font_yellow),
        ("15 – 25", "KORKEA RISKI", "Punainen", "Ei sallittu ilman fyysisiä suojalaitteita, Hätä-Seis -painiketta ja nopeuden rajoitusta.", fill_red, font_red)
    ]
    for r_idx, (rng, lvl, col_n, act, fill_s, font_s) in enumerate(levels, 18):
        c1 = ws2.cell(row=r_idx, column=1, value=rng)
        c1.alignment = Alignment(horizontal="center")
        c2 = ws2.cell(row=r_idx, column=2, value=lvl)
        c2.fill = fill_s
        c2.font = font_s
        c2.alignment = Alignment(horizontal="center")
        ws2.cell(row=r_idx, column=3, value=act)

    ws2.column_dimensions["A"].width = 12
    ws2.column_dimensions["B"].width = 24
    ws2.column_dimensions["C"].width = 65

    # Save to workspace and artifact
    wb.save(str(OUTPUT_EXCEL))
    print(f"Excel saved to {OUTPUT_EXCEL}")

    ARTIFACT_EXCEL.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(ARTIFACT_EXCEL))
    print(f"Excel saved to artifact: {ARTIFACT_EXCEL}")

if __name__ == "__main__":
    create_risk_excel()
