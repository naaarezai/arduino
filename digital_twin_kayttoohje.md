# Robot OLP Studio – Digitaalisen Kaksosen Kattava Käyttöohje

Tämä opas esittelee **Robot OLP Studio (6-DOF Industrial Twin)** -ohjelmiston kaikki toiminnot, työtilat, työkalurivit, ohjauspaneelit sekä kalibrointidialogit. Ohjelmisto yhdistää teollisuusrobotiikan etäohjelmoinnin (Offline Programming, OLP), fysiikka- ja kinematiikkasimulaation sekä reaaliaikaisen laitteisto-ohjauksen (Bluetooth BLE & USB).

---

## Sisällysluettelo
1. [Lataus GitHubista ja Käyttöönotto (Quickstart)](#1-lataus-githubista-ja-käyttöönotto)
   - [Ohjelmiston lataus GitHubista](#11-ohjelmiston-lataus-githubista)
   - [Järjestelmävaatimukset ja valmistelu](#12-järjestelmävaatimukset-ja-valmistelu)
   - [Python-riippuvuuksien asennus](#13-python-riippuvuuksien-asennus)
   - [Digitaalisen Kaksosen käynnistys](#14-digitaalisen-kaksosen-käynnistys)
   - [Fyysisen Arduino-ohjaimen valmistelu](#15-fyysisen-arduino-ohjaimen-valmistelu)
2. [Järjestelmän arkkitehtuuri ja yleisnäkymä](#2-järjestelmän-arkkitehtuuri-ja-yleisnäkymä)
3. [Päätyötilat (Workspaces)](#3-päätyötilat-workspaces)
   - [Program (OLP) -työtila](#31-program-olp--etäohjelmointi)
   - [Simulation -työtila](#32-simulation--liikeratasimulaatio)
   - [Layout & Connections -työtila](#33-layout--connections--asettelu-ja-laitteisto)
4. [Yläpalkki (Ribbon Bar) & Turvatoiminnot](#4-yläpalkki-ribbon-bar--turvatoiminnot)
5. [3D-Simulaatiotila ja Katselutyökalut](#5-3d-simulaatiotila-ja-katselutyökalut)
6. [Yhteyspalkki (Connection Bar)](#6-yhteyspalkki-connection-bar)
7. [OLP Ohjelmointipaneeli (Statement Tree & Liikekäskyt)](#7-olp-ohjelmointipaneeli-statement-tree--liikekäskyt)
8. [Simulaation ohjauspaneeli & Laitteistolähetys](#8-simulaation-ohjauspaneeli--laitteistolähetys)
9. [Käsiajo (Jog Controls) & Nivelten säätö](#9-käsiajo-jog-controls--nivelten-säätö)
10. [Laitteiston kalibrointi & Nollapisteen trimmi (Calibration Dialog)](#10-laitteiston-kalibrointi--nollapisteen-trimmi)
11. [Työkalujen ja TCP:n määritys (Tool & End-Effector Setup)](#11-työkalujen-ja-tcpn-määritys)
12. [Työkappaleiden asemointi ja kiinnittimet (Workpiece Transform)](#12-työkappaleiden-asemointi-ja-kiinnittimet)
13. [Riskienhallinta ja Turvallisuusarviointi (Risk Assessment Matrix)](#13-riskienhallinta-ja-turvallisuusarviointi)
14. [Yhteenveto & Pikaopas uuden ohjelman luontiin](#14-yhteenveto--pikaopas-uuden-ohjelman-luontiin)

---

## 1. Lataus GitHubista ja Käyttöönotto

### 1.1 Ohjelmiston lataus GitHubista

Projektin täysi lähdekoodi, 3D-mallit ja Arduino-ohjelmisto sijaitsevat GitHubissa:  
🔗 **`https://github.com/naaarezai/arduino`**

Voit ladata ohjelmiston käyttöösi kahdella eri tavalla:

#### Tapa A: Suora ZIP-lataus selaimella (Helpoin tapa – ei vaadi Gitiä)
1. Avaa nettiselaimella osoite: **`https://github.com/naaarezai/arduino`**
2. Klikkaa vihreää **`<> Code`** -painiketta sivun yläoikealla.
3. Valitse ponnahdusvalikosta **`Download ZIP`**.
4. Kun lataus on valmis, etsi tiedosto `arduino-main.zip` Lataukset (Downloads) -kansiostasi.
5. Klikkaa tiedostoa hiiren oikealla painikkeella ja valitse **`Pura kaikki... (Extract All)`** haluamaasi kansioon.

#### Tapa B: Kloonaus Git-komentorivillä (Suositeltu)
Avaa PowerShell tai komentokehote (CMD) ja suorita seuraava komento:
```bash
git clone https://github.com/naaarezai/arduino.git
cd arduino
```

---

### 1.2 Järjestelmävaatimukset ja valmistelu

Varmista ennen ohjelmiston ajamista, että tietokoneellasi on:
1. **Python (versio 3.10 tai uudempi)**:
   - Lataa osoitteesta: [python.org](https://www.python.org/downloads/)
   - > [!IMPORTANT]
   - > **Tärkeä huomio asennusvaiheessa:** Laita ehdottomasti rasti ruutuun: **`Add Python to PATH`** (tai *"Add python.exe to PATH"*), jotta Python-komennot toimivat suoraan komentoriviltä!
2. **Arduino IDE (Valinnainen)**:
   - Tarvitaan vain, jos ohjataan fyysistä robottikäsivartta. Ladattavissa osoitteesta: [arduino.cc](https://www.arduino.cc/en/software)

---

### 1.3 Python-riippuvuuksien asennus

Ohjelmisto tarvitsee muutaman standardin Python-kirjaston (PyQt5 graafiseen käyttöliittymään, PyVista 3D-grafiikkaan, pyserial ja bleak laiteyhteyksiin).

Avaa PowerShell tai komentokehote projektikansiossa ja suorita:
```bash
pip install -r requirements.txt
```

Voit asentaa kirjastot myös suoralla komennolla:
```bash
pip install PyQt5 pyvista pyvistaqt numpy pyserial bleak markdown
```

---

### 1.4 Digitaalisen Kaksosen käynnistys

Voit avata ohjelmiston erittäin helposti:

#### Tapa 1: Yhdellä klikkauksella (Windows)
- Kaksoisnapsauta projektin pääkansiossa olevaa käynnistintä:  
  👉 **`run_digital_twin.bat`**
- Sovellus käynnistyy heti itsenäisesti.

#### Tapa 2: Komentoriviltä
```bash
cd digital_twin
python main.py
```

> [!NOTE]
> **Käyttö ilman fyysistä robottia:**  
> Digitaalista kaksosta voi käyttää ja ohjelmoida täysin itsenäisesti ilman fyysistä robottia. Ohjelma käynnistyy oletuksena **OFFLINE (Simulaatio)** -tilassa, jossa voit opettaa liikeratoja, ajaa virtuaalisia simulaatioita, testata laviointivelhoa ja viedä teollisuusrobottikoodia.

---

### 1.5 Fyysisen Arduino-ohjaimen ohjelmointi (Valinnainen)

Kun haluat kytkeä fyysisen robottikäsivarren tietokoneeseen:
1. Yhdistä Arduino USB-kaapelilla tietokoneeseen.
2. Avaa Arduino IDE:ssä tiedosto:  
   `arduino_firmware/arduino_arm_controller/arduino_arm_controller.ino`
3. Valitse **Tools ➔ Board** (esim. *Arduino Uno* tai *Arduino Mega*) ja valitse oikea sarjaportti kohdasta **Tools ➔ Port**.
4. Klikkaa nuolipainiketta **Upload** (Lataa koodi kortille).
5. Avaa Digital Twin, siirry työtilaan **Layout & Connections** ja paina **Yhdistä (Online)**!

---

## 2. Järjestelmän arkkitehtuuri ja yleisnäkymä

Robot OLP Studio toimii siltana virtuaalisen 3D-mallin ja fyysisen 6-akselisen nivelvarsirobotin välillä. Se noudattaa modernin teollisuusautomaation standardeja:

- **Eteenpäin- ja käänteiskinematiikka (FK/IK)**: Robotin kärjen (TCP, Tool Center Point) laskenta X, Y, Z -koordinaatistossa sekä nivelkulmien J1 – J6 ratkaiseminen reaaliaikaisesti.
- **Törmäystarkastelu & Ulottuvuusanalyysi**: Työpöydän ja kappaleiden rajapintojen seuranta sekä robotin kinemaattisen työalueen (Reach Envelope) visualisointi.
- **Teollisuusrobotin koodivienti**: Liikeradat voidaan kääntää suoraan teollisuusrobottien ohjelmointikielille (**KUKA KRL**, **ABB RAPID**, **G-Code**).

---

## 3. Päätyötilat (Workspaces)

Käyttöliittymä jakautuu kolmeen optimoituun työtilaan, joita vaihdetaan yläreunan välilehdillä.

### 3.1 Program (OLP) – Etäohjelmointi

![Program OLP -työtila](screenshots/01_full_window_program_olp.png)

> [!NOTE]
> **Program (OLP)** on päänäkymä liikeratojen luomiseen ja muokkaamiseen. Vasemmalla on interaktiivinen 3D-työskentelyalue ja oikealla hierarkkinen lausekepuu (Statement Tree), pikapainikkeet liikekäskyille sekä kompakti karteesinen käsiajo.

**Tärkeimmät toiminnot tässä tilassa:**
- Pisteiden opettaminen suoraan 3D-näkymästä tai syöttämällä asteet ja koordinaatit.
- Liiketyyppien valinta: `PTP` (Point-to-Point nivelajo), `LIN` (Lineaarinen suoraviiva-ajo) ja `Weave` (Hitsauspujotus).
- Kouran (Gripper) avaaminen ja sulkeminen sekä odotusviiveiden asetus.
- Koodin kääntäminen teollisuusrobottien syntaksiin (KUKA / ABB).

---

### 3.2 Simulation – Liikeratasimulaatio

![Simulation -työtila](screenshots/02_full_window_simulation.png)

> [!TIP]
> **Simulation**-tilassa tarkistetaan ohjelmoitujen liikeratojen sujuvuus, singulaarisuudet, nopeusprofiilit ja mahdolliset törmäykset ennen ajoa fyysiselle robotille.

**Tärkeimmät toiminnot tässä tilassa:**
- Ohjelman toisto reaaliajassa, tauotus ja askellus eteen/taaksepäin.
- Aikajanalukija: liikeradan tarkastelu sekunti sekunnilta.
- Nopeusskaalaus (10 % – 200 %).
- **Reaaliaikainen suoratoisto (Stream to Physical Robot)**: mahdollistaa fyysisen robotin ajamisen täsmälleen virtuaalimallin tahtiin.

---

### 3.3 Layout & Connections – Asettelu ja laitteisto

![Layout & Connections -työtila](screenshots/03_full_window_layout_connections.png)

> [!IMPORTANT]
> Tässä tilassa hallitaan solun laitteistoyhteyksiä, suoritetaan servokohtainen manuaaliajo liukusäätimillä, määritetään pika-asennot (Home, Ready, Reach, Pick) sekä käännetään moottorien suunnat (`Inv`).

---

## 4. Yläpalkki (Ribbon Bar) & Turvatoiminnot

![Yläpalkki](screenshots/04_top_ribbon_workspace_bar.png)

Yläpalkki on aina näkyvissä riippumatta aktiivisesta työtilasta. Se sisältää solun kriittiset ohjauspisteet:

| Elementti | Kuvaus / Toiminto | Pikanäppäin |
| :--- | :--- | :--- |
| **ROBOT OLP STUDIO** | Ohjelmiston nimilogo ja tilainfo. | - |
| **Program (OLP)** | Vaihtaa liikeratojen ohjelmointinäkymään. | `F1` |
| **Simulation** | Vaihtaa simulaatio- ja toistonäkymään. | `F2` |
| **Layout & Connections** | Vaihtaa asettelu-, yhteys- ja liukusäädinnäkymään. | `F3` |
| **💾 Tallenna projekti** | Tallentaa solun liikeradat, pisteet ja asetukset `.json`-projektitiedostoon. | `Ctrl + S` |
| **📂 Avaa projekti** | Avaa aiemmin tallennetun robottiohjelman. | `Ctrl + O` |
| **⛔ HÄTÄ-SEIS (Esc)** | **Kriittinen turvatoiminto**: Pysäyttää välittömästi simulaation ja katkaisee servojen liikkeen fyysisellä robotilla. | `Esc` |
| **Tilanäyttö (Oikea laita)** | Ilmoittaa yhteyden tilan vihreällä (`ONLINE (BLE: Arduino-Arm)`) tai harmaalla/punaisella (`OFFLINE`). | - |

---

## 5. 3D-Simulaatiotila ja Katselutyökalut

3D-näkymässä renderöidään robottisolu, nivelvarsi, työpöytä, kiinnittimet ja työstettävät kappaleet millintarkasti.

![3D-työkalupalkki](screenshots/05_viewport_3d_toolbar.png)

![3D-näkymä ja työpöytä](screenshots/06_3d_viewport_robot_workcell.png)

### 3D-työkalupalkin toiminnot vasemmalta oikealle:
1. **Camera: Isometric, Top, Side**:
   - `Isometric`: Asettaa viistokuvakulman yleisnäkymää varten.
   - `Top`: Vaihtaa kohtisuoraan ylänäkymään (helpottaa X/Y-linjausta).
   - `Side`: Vaihtaa sivuprofiiliin (helpottaa Z-korkeuksien arviointia).
2. **Import Part**:
   - Avaa tiedostoselaimen ulkoisten CAD-mallien (`.stl`, `.obj`, `.ply`) tuomiseksi työpöydälle.
3. **Kappaleet (Pikavalikko)**:
   - Lataa valmiita standardoituja esimerkkikappaleita: `Hitsauslevy (Weld Plate)`, `Laatikko (Box Fixture)`, tai `Putkiliitos (Pipe Joint)`.
4. **Asemoi...**:
   - Avaa työkappaleen siirto- ja kääntötyökalun ([Workpiece Transform Dialog](#12-työkappaleiden-asemointi-ja-kiinnittimet)).
5. **Tool & TCP...**:
   - Avaa työkalupään ja Tool Center Pointin hallinnan ([Tool Manager Dialog](#11-työkalujen-ja-tcpn-määritys)).
6. **Reach Envelope**:
   - Kytkee päälle/pois sinisen läpikuultavan puolipallon, joka kuvaa robotin maksimaalista kinemaattista ulottuvuutta (säde R ≈ 380 mm).
7. **Interactive Gizmo**:
   - Aktivoi 3D-interaktiivisen ohjausankkurin suoraan kouran kärkeen. Raahaamalla nuolia robottia voidaan liikuttaa vapaasti tilassa käänteiskinematiikan (IK) ohjaamana.
8. **Snap TCP**:
   - Kohdistaa työkalun kärjen automaattisesti työkappaleen lähimpään särmään, kulmaan tai saumaan.
9. **Koordinaattinäyttö**:
   - Näyttää reaaliaikaisesti työkalun kärjen sijainnin: `TCP: X: ... | Y: ... | Z: ... mm` sekä nivelasteet J1 – J6.

---

## 6. Yhteyspalkki (Connection Bar)

![Yhteyspalkki](screenshots/07_connection_bar.png)

Yhteyspalkki vastaa tiedonsiirrosta fyysisen Arduino/ESP32-ohjainkortin ja PC-ohjelmiston välillä.

- **Yhteystapa**:
  - `Bluetooth (BLE)`: Langaton tiedonsiirto matalalla latenssilla.
  - `USB (Sarjaportti / COM)`: Perinteinen kaapeliyhteys (115200 baud).
- **Laitelistaus**: Näyttää löydetyt laitteet ja signaalinvoimakkuuden (esim. `Arduino-Arm [-45 dBm]`).
- **Etsi (BLE) / Etsi portit**: Skannaa lähialueen Bluetooth-laitteet tai kytketyt USB-sarjaportit.
- **Yhdistä / Katkaise yhteys**: Avaa tai sulkee kaksisuuntaisen sarjaliikenneyhteyden.
- **Pikalinkit**:
  - `Hardware Zero-Offset & Trim Calibration...`: Siirtyy suoraan servojen kalibrointiin.
  - `End-Effector & TCP Setup...`: Siirtyy työkalun säätöihin.

---

## 7. OLP Ohjelmointipaneeli (Statement Tree & Liikekäskyt)

![OLP Ohjelmointipaneeli](screenshots/08_statement_tree_olp_panel.png)

Tämä paneeli on etäohjelmoinnin ydin. Ohjelma rakennetaan loogisista lausekkeista, joita robotti suorittaa järjestyksessä.

### Liikekäskyjen lisäys:
- **`+ PTP (Nivelajo)`**:
  - Pisteestä toiseen siirtymä, jossa kaikki nivelet liikkuvat samanaikaisesti optimoiden liikeajan. Käytetään siirtymisessä ja lähestymisasennoissa.
- **`+ LIN (Lineaarinen liike)`**:
  - Kärki liikkuu suoraa viivaa pitkin karteesisessa avaruudessa. Välttämätön hitsaussaumoissa, liimauksessa ja koneistuksessa. Askelkoko ja siirtonopeus skaalautuvat automaattisesti asetetun nopeusprosentin mukaan.
- **`+ Weave (Pujotus)`**:
  - Lineaarinen liike, johon yhdistetään sini- tai siksak-muotoinen poikittaisvärähtely (täyttöhitsaus).
- **`+ Koura (Gripper)`**:
  - Kouran asennon säätö (0° = auki, 180° = kiinni).
- **`+ Odotus (Wait)`**:
  - Asettaa aikaviiveen (esim. 1,5 s osan tarttumista varten).
- **`+ Nopeus (Speed)`**:
  - Muuttaa seuraavien liikkeiden maksiminopeutta (1 % – 100 %).

### 📦 Pick & Place ja Laviointi-/Pinoamisvelho (Palletizing & Stacking):
Työkaluriviltä avautuva **`📦 Pick & Place -apuri`** sisältää täyden teollisuustason laviointi- ja pinoamisautomaation neljällä toimintatilalla:
1. **`📦 Rivi -> Pino` (Pinoaminen):** Poimii kappaleet pöydältä tai syöttimestä ja pinoaa ne automaattisesti päällekkäin torniksi (korkeus Z = Z₀ + k × h).
2. **`📤 Pino -> Rivi` (Pinon purku):** Purkaa kuutiotornin huipulta alkaen (huipulta pöytätasoon: Z_top ➔ Z₀) ja asettelee ne suoraan siistiin riviin pöydälle.
3. **`🏗️ Pino -> Pino` (Pinon siirto):** Siirtää koko kuutiotornin toiseen paikkaan (ottaa huipulta ja kasaa uuteen pinoon alhaalta ylös).
4. **`➡️ Yksittäissiirto`:** Standardi 10-vaiheinen kappaleensiirto.

> [!TIP]
> **Dynaaminen turvakorkeus (Z_safe):** Apuri laskee liikeradoille automaattisesti turvakorkeuden aina **koko pinon yläpuolelle**. Robotti ei koskaan kolhi tai kaada jo pinottuja kuutioita sivulta päin siirtyessään!

### Liikenopeuden (%) ja kestoajan (ms) automaattinen laskenta:
Lausekepuun sarakkeessa **Speed / Duration** ilmoitetaan sekä nopeusprosentti että liikkeen kestoaika millisekunteina (esim. `50% (3000 ms)`):
* Ohjelma laskee kestoajan automaattisesti teollisuuskaavalla:
  **Kesto (ms) = 1500 ms × (100 / Nopeus %)**
* **100 % nopeus:** ➔ **1500 ms** (1,5 s – normaali teollisuusnopeus)
* **50 % nopeus:** ➔ **3000 ms** (3,0 s – puolet hitaampi ja rauhallinen siirto)
* **25 % nopeus:** ➔ **6000 ms** (6,0 s – hidas, tarkka ja vakaa siirto)
* **Muokkaus:** Tuplaklikkaa mitä tahansa lausekeriviä OLP-puussa syöttääksesi uuden nopeusprosentin; kestoaika ja simulaation liikenopeus päivittyvät heti lennossa!

### Ohjelmarakenteen hallinta:
- **`Opetus (Teach)`**: Päivittää valitun pisteen koordinaatit vastaamaan robotin nykyistä asentoa.
- **`Poista`**: Poistaa valitun käskyn puusta.
- **`Siirrä Ylös / Alas`**: Vaihtaa suoritusjärjestystä.
- **Koodivienti**:
  - `Vie KRL`: Tuottaa KUKA-yhteensopivan `.src`-tiedoston.
  - `Vie RAPID`: Tuottaa ABB-yhteensopivan `.mod`-tiedoston.
  - `Vie G-Code`: Tuottaa CNC/3D-tulostusstandardin mukaista G-koodia.

---

## 8. Simulaation ohjauspaneeli & Laitteistolähetys

![Simulaatiopaneeli](screenshots/09_simulation_player_panel.png)

Simulaatiopaneeli mahdollistaa luodun OLP-ohjelman visuaalisen testauksen ja sen ajamisen fyysiselle robotille:

- **`▶ Toista (Play)`**: Käynnistää liikeratasimulaation alusta tai nykyisestä kohdasta.
- **`⏸ Tauko (Pause)`**: Pysäyttää simulaation tarkastelua varten.
- **`⏹ Pysäytä (Stop)`**: Resetoi simulaation alkuasentoon.
- **`⏮ / ⏭ Askel (Step)`**: Siirtää simulaatiota yhden käskyn tai aikayksikön kerrallaan.
- **`Toista jatkuvasti (Loop)`**: Ajaa ohjelmaa silmukassa (esim. messuesittelyt tai kestotestit).
- **Aikajana (Timeline Slider)**: Liukusäädin koko ohjelman aikajanan vapaaseen kelaamiseen.
- **Nopeuskerroin**: Simulaationopeus 0,1× – 2,0×.
- **`⚡ Aja fyysistä robottia (Stream to Arm)`**:
  > [!CAUTION]
  > Kun tämä kytkin on aktiivinen ja laite on yhdistetty, PC lähettää jokaisella simulaatioaskeleella reaaliaikaiset servokulmat suoraan moottoreille. Varmista aina vapaa liikealue ennen käynnistystä!

---

## 9. Käsiajo (Jog Controls) & Nivelten säätö

Robot OLP Studiossa on kaksi käsiajotapaa: kompakti karteesinen ajo ja täysi nivelpaneeli.

### 9.1 Kompakti käsiajo (Compact Jog)
![Kompakti Jog-paneeli](screenshots/10_compact_jog_panel.png)

- **Karteesinen suuntaliike (X, Y, Z)**:
  - `X+ / X-`: Liikuttaa kärkeä eteen/taakse työpöydällä.
  - `Y+ / Y-`: Liikuttaa kärkeä vasemmalle/oikealle.
  - `Z+ / Z-`: Nostaa tai laskee kärkeä pystysuunnassa.
  - **Askelkoko**: Valittavissa `1 mm` (hienosäätö), `10 mm` (normaali) tai `50 mm` (nopea siirto).
- **Nivelkohtainen asteajo (J1 – J6)**:
  - Napeilla `+` ja `-` käännetään kutakin niveltä kerrallaan askelkoon ollessa `1°`, `5°` tai `15°`.
- **`Opetusasento (Teach Current)`**: Luo suoraan uuden käskyn nykyiseen asentoon.

### 9.2 Täysi nivelten säätöpaneeli (Joint Sliders)
![Nivelten liukusäätimet](screenshots/11_joint_sliders_presets.png)

- **Liukusäätimet**:
  - `J1 - Jalusta (Base)`: Kääntö 0° – 180° vaakatasossa.
  - `J2 - Olkapää (Shoulder)`: Päävarsi eteen/taakse (0° – 180°).
  - `J3 - Kyynärpää (Elbow)`: Kyynärvarsi ylös/alas (0° – 180°).
  - `J4 - Ranne Pysty (Pitch)`: Työkalun kallistus (0° – 180°).
  - `J5 - Ranne Kierto (Roll)`: Työkalun aksiaalinen pyöritys (0° – 180°).
  - `J6 - Koura (Gripper)`: Tarttujan aukaisu ja puristus (0° – 180°).
- **`Inv` (Invert Servo Logic)**:
  - Kääntää ohjelmiston liikesuunnan päinvastaiseksi (180° - asetusarvo), jos fyysinen servomoottori on asennettu peilikuvana.
- **Pika-asennot (Quick Presets)**:
  - `Koti (Home)`: Perusasento [90°, 90°, 90°, 90°, 90°, 20°].
  - `Valmis (Ready)`: Valmiusasento kappaleen yläpuolella.
  - `Kurotus (Reach)`: Vaakasuora kurotus eteenpäin.
  - `Poiminta (Pick)`: Pystysuora tartunta-asento pöytätasoon.

### 9.3 Arduinon S-Curve -pehmennys & Synkronoitu moninivelliike
Fyysisen robotin moottoriohjaus sisältää teollisuusrobottien käyttämän **pehmeän kiihtyvyys- ja jarrutusrampin (S-Curve)**:
* **🌊 Pehmeä liikkeellelähtö (Soft Acceleration):** Servot eivät rykäise täydellä nopeudella, vaan kiihtyvät tasaisesti nollasta ramppiparametrilla `accelStep = 0.015`.
* **🪶 Pehmeä jarrutus (Deceleration Ramp):** Noin 6° – 8° ennen tavoitetta nopeus vaimenee tasaisesti nollaan estäen tärähdykset ja hammasrattaiden kulumisen.
* **🤝 Synkronoitu moninivelajo (Coordinated Multi-Axis Motion):** Jos useampi nivel kääntyy yhtä aikaa (esim. Olkapää 60° ja Ranne 15°), Arduino hidastaa lyhyemmän matkan tekevää niveltä suhteessa niin, että **kaikki 6 niveltä aloittavat ja saapuvat tavoitteeseen täsmälleen samaan aikaan**.
* **⚡ Dynaamiset nopeuskomennot:** Sarjaportin ja BLE-yhteyden kautta voidaan lähettää lennosta nopeuskomentoja (esim. `SPD:35` tai `SPEED:50`) säätämään maksiminopeutta ilman koodin uudelleenlatausta.

---

## 10. Laitteiston kalibrointi & Nollapisteen trimmi

![Kalibrointi-ikkuna](screenshots/12_dialog_calibration.png)

Kalibrointidialogi takaa, että digitaalisen kaksosen asennot vastaavat tarkasti fyysistä robottia:

1. **Trim Offset (±30°)**:
   - Kompensoi servon hammastuksen mahdollisen pienen asennusvirheen niin, että 90° komento asettaa varren täsmälleen luotisuoraan kulmaan.
2. **Min / Max -rajat (Software Limits)**:
   - Rajoittaa servojen liikealuetta mekaanisten esteiden tai johtojen kiristymisen estämiseksi.
3. **Inversion Checkboxes**:
   - Pysyvä suunnanvaihto servotasolla.
4. **`Testaa asentoa`**:
   - Lähettää välittömästi testikulmat fyysisille servoille ilman ohjelman tallennusta.
5. **`Tallenna EEPROM / Profiili`**:
   - Tallentaa kalibrointiarvot `calibration.json`-tiedostoon ja ohjainkortin muistiin.

---

## 11. Työkalujen ja TCP:n määritys

![Työkalujen hallinta](screenshots/13_dialog_tool_manager.png)

Robot OLP Studio tukee useita erilaisia työkalupäitä (End-Effectors):

- **Työkalutyypin valinta**:
  - `2-Leukakoura (Parallel Gripper)`: Standardi tarttuja kappaleiden siirtelyyn.
  - `Hitsauspoltin (Welding Torch)`: Polttimen suutin ja kaasuhylsy hitsausratojen suunnitteluun.
  - `Tyhjiötarrain (Suction Cup)`: Imukuppitarrain levyjen käsittelyyn.
  - `Kynä / Piirrin (Pen Plotter)`: Tarkkaan 2D-piirtämiseen ja kalibrointikokeisiin.
- **TCP Offset (X, Y, Z)**:
  - Siirtymä robotin viimeisen laipan keskipisteestä työkalun todelliseen toimintapisteeseen (esim. hitsauslangan kärki tai kouran tartuntakeskipiste).
- **Orientaatiokorjaus (Tool Angles)**:
  - Työkalun kallistus- ja kiertokulmat ranteeseen nähden.

---

## 12. Työkappaleiden asemointi ja kiinnittimet

![Työkappaleen asemointi](screenshots/14_dialog_workpiece_transform.png)

Tässä dialogissa asetetaan työpöydälle tuodut kappaleet oikeaan asentoon suhteessa robotin jalustaan:

- **Sijainti pöydällä (X, Y, Z mm)**:
  - Siirtää kappaletta pöytätasolla. Positiivinen X on eteenpäin, positiivinen Y vasemmalle ja Z pystysuoraan ylös.
- **Rotaatio (Rot Z)**:
  - Pyörittää työkappaletta pystyakselinsa ympäri haluttuun kulmaan (0° – 360°).
- **`Snap to Table`**:
  - Laskee työkappaleen automaattisesti tarkasti pöydän pintaan (Z = 0 mm), jolloin vältytään leijuvilta tai pöytään uppoavilta kappaleilta.
- **`Poista kappale`**:
  - Tyhjentää kiinnittimen solusta.

---

## 13. Riskienhallinta ja Turvallisuusarviointi (Risk Assessment Matrix)

Robottisolun, virtuaalisimulaation ja fyysisen laitteiston turvallisuusanalyysi perustuu standardoituun riskinarviointimalliin. Riskitaso määritetään todennäköisyyden ja vaikutuksen tulona:  
**Riskitaso = Todennäköisyys (1–5) × Vaikutus (1–5)**

- **1–6 (Matala riski, Vihreä):** Hyväksyttävä riski, normaali valvonta ja peruskäyttö riittävät.
- **7–14 (Kohtalainen riski, Keltainen):** Vaatii ennaltaehkäiseviä suojatoimia, simulaatiotestausta ja ohjelmallisia estoja.
- **15–25 (Korkea riski, Punainen):** Ei sallittu ilman tiukkoja turvatoimia (kuten Hätä-Seis ja mekaaniset suojat).

### Riskienhallintataulukko:

| Riski | Todennäköisyys (1–5) | Vaikutus (1–5) | Riskitaso (PxV) | Ennaltaehkäisevät toimet | Korjaavat toimet, jos riski toteutuu |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **1. Fyysinen törmäys työpöytään, esteeseen tai robotin itsetörmäys** | 3 | 4 | **12** (Kohtalainen) | Liikeratojen pakollinen ennakkotestaus 3D Digital Twin -simulaatiossa, automaattinen AABB-törmäystarkastus ja dynaaminen turvakorkeus (Z_safe). | Välitön **HÄTÄ-SEIS (Esc)** -pysäytys, virransyötön katkaisu servoilta, mekaanisen kunnon tarkastus ja paluu turvalliseen koti-asentoon (Home Pose). |
| **2. Tiedonsiirtoyhteyden katkeaminen (BLE/USB) kesken ajon** | 3 | 3 | **9** (Kohtalainen) | Arduinon ohjelmistollinen watchdog / timeout-turvatoiminto, laadukas USB-kaapeli tai häiriötön BLE-yhteys lyhyellä lähetysetäisyydellä. | Arduino pysäyttää servot nykyiseen asentoon estäen hallitsemattoman liikkeen. Yhteyden uudelleenskannaus Digital Twinin *Layout & Connections* -paneelista. |
| **3. Servomoottorien ylikuormitus, virranpuute tai ylikuumeneminen** | 3 | 3 | **9** (Kohtalainen) | Erillinen riittävä teholähde (5V / 4–6A) servoille (ei virransyöttöä Arduinon 5V-linjasta), S-Curve -pehmennysrampit virtapiikkien estämiseksi (`accelStep = 0.015`). | Servojen ajaminen kuormattomaan lepoasentoon (Ready/Home), jäähdytystauko, teholähteen jännitteen ja servokohtaisen virrankulutuksen tarkistus mittarilla. |
| **4. Käyttäjän puristumis- tai satuttamistapaturma (Koneturvallisuus)** | 2 | 3 | **6** (Matala) | Turvaetäisyyden noudattaminen solun ollessa aktiivinen, alhaiset maksiminopeudet (25 % – 50 %) opetusvaiheessa ja näppäimistön Hätä-Seis (`Esc`) aina käden ulottuvilla. | Välitön hätäpysäytys (`Esc`), kouran vapauttaminen, tarvittavat ensiaputoimet ja tapaturman syyn analysointi ennen uudelleenkäynnistystä. |
| **5. Kinematiikan singulaarisuus tai ulottuvuusrajan ylitys (IK Failure)** | 2 | 3 | **6** (Matala) | Kinematiikkamoottorin rajaprojisointi (Reach Envelope R ≈ 380 mm), ohjelmistolliset nivelrajat (0° – 180°) ja IK-solverin varoitukset ennen käskyn tallennusta. | Ohjelma hylkää virheellisen liikekäskyn ja antaa varoitusdialogin; siirretään tavoitepistettä saavutettavalle alueelle 3D Gizmolla tai karteesisella käsiajolla. |
| **6. Python-riippuvuuksien tai ympäristön asennusvirhe** | 3 | 2 | **6** (Matala) | Valmis `requirements.txt`-tiedosto, yhden klikkauksen `run_digital_twin.bat` -käynnistin ja selkeät [kayttoonotto_ohje.pdf](file:///c:/Users/nasra/Downloads/Arduino/kayttoonotto_ohje.pdf) -ohjeet. | Pythonin PATH-ympäristömuuttujan korjaus, virtuaaliympäristön (`venv`) luominen ja puuttuvien kirjastojen asennus komennolla `pip install -r requirements.txt`. |
| **7. Servojen nollapisteen tai linkuston ryömintä (Mekaaninen epätarkkuus)** | 3 | 2 | **6** (Matala) | Säännöllinen nollapisteen tarkastus Digital Twinin kalibrointityökalulla, trim-arvojen pysyvä tallennus `calibration.json`-profiiliin ja ruuviliitosten kiristys. | Kalibrointidialogin avaaminen (*Hardware Zero-Offset & Trim Calibration*), nollapisteen nopea hienosäätö (Trim ±30°) ja arvojen tallennus ohjainkortille. |
| **8. Projektitiedostojen tai ohjelmoitujen liikeratojen katoaminen** | 1 | 4 | **4** (Matala) | Git-versionhallinnan käyttö (`origin/main`), JSON-ohjelmarakenteen automaattinen validointi ja säännöllinen tallennus (`Ctrl + S`). | Projektin palautus automaattisesta varmuuskopiosta tai aiemmasta Git-commitista. |

---

## 14. Yhteenveto & Pikaopas uuden ohjelman luontiin

```mermaid
flowchart TD
    A["1. Yhdistä laite (BLE / USB)"] --> B["2. Valitse työkalu & lataa työkappale"]
    B --> C["3. Ohjelmoi liikerata (PTP / LIN / Gripper)"]
    C --> D["4. Testaa liikerata Simulation-tilassa"]
    D --> E{"Törmäyksiä tai rajanylityksiä?"}
    E -- Kyllä --> C
    E -- Ei --> F["5. Aja robottia (Stream to Arm) tai Vie KRL/RAPID"]
```

> [!TIP]
> **Käyttövinkki:** Aloita aina opettamalla `Home`-asento ensimmäiseksi pisteeksi, lähesty kappaletta `PTP`-liikkeellä ja suorita varsinainen työstö tai poiminta lineaarisella `LIN`-liikkeellä.
