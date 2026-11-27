# Robot OLP Studio – Pika-asennus ja Käyttöönotto-opas

Tämä opas neuvoo vaihe vaiheelta, miten **Robot OLP Studio (6-DOF Digitaalinen Kaksonen)** ladataan virallisesta GitHub-repositoriosta, miten tietokone valmistellaan ohjelmiston ajamista varten ja miten sovellus käynnistetään.

---

## 1. Ohjelmiston lataaminen GitHubista

Projektin virallinen GitHub-sivu:  
🔗 **[https://github.com/naaarezai/arduino](https://github.com/naaarezai/arduino)**

Voit valita itsellesi sopivamman lataustavan:

### Tapa A: Suora ZIP-lataus selaimella (Suositeltu peruskäyttäjille – Ei vaadi Gitiä)
1. Avaa nettiselaimessasi osoite: **`https://github.com/naaarezai/arduino`**
2. Klikkaa sivun oikeasta yläreunasta vihreää **`<> Code`** -painiketta.
3. Valitse avautuvasta pudotusvalikosta **`Download ZIP`**.
4. Avaa tietokoneesi *Lataukset (Downloads)* -kansio ja etsi ladattu tiedosto (esim. `arduino-main.zip`).
5. Klikkaa `.zip`-tiedostoa hiiren oikealla painikkeella ja valitse **`Pura kaikki... (Extract All)`**.
6. Valitse kansio (esim. `C:\Users\Käyttäjä\Arduino`) ja pura tiedostot.

### Tapa B: Kloonaus Git-komennolla (Suositeltu kehittäjille)
Avaa PowerShell, Windows Terminal tai komentokehote (CMD) ja aja komento:
```bash
git clone https://github.com/naaarezai/arduino.git
cd arduino
```

---

## 2. Esivaatimukset ja tietokoneen valmistelu

### 2.1 Python-asennus (Versio 3.10 tai uudempi)
Ohjelmisto toimii Python 3 -ympäristössä:
1. Jos tietokoneellasi ei ole vielä Pythonia, lataa se osoitteesta: **[https://www.python.org/downloads/](https://www.python.org/downloads/)**
2. Suorita ladattu asennusohjelma (`python-3.x.x.exe`).
3. > [!IMPORTANT]
   > **KRIITTISEN TÄRKEÄ VAIHE ASENNUKSESSA:**  
   > Laita asennusikkunan ensimmäisellä sivulla rasti ruutuun:  
   > ☑ **`Add python.exe to PATH`** (tai *"Add Python to PATH"*).  
   > Tämä mahdollistaa Pythonin ja `pip`-pakettien ajamisen mistä tahansa komentorivi-ikkunasta.

### 2.2 Arduino IDE (Valinnainen – vain fyysiselle robotille)
Jos haluat kytkeä ja ohjata fyysistä robottikäsivartta, lataa Arduino IDE osoitteesta:  
🔗 **[https://www.arduino.cc/en/software](https://www.arduino.cc/en/software)**

---

## 3. Python-kirjastojen (Riippuvuuksien) asennus

Digitaalinen kaksonen hyödyntää PyQt5:tä graafiseen käyttöliittymään, PyVistaa 3D-fysiikkanäkymään sekä sarja- ja Bluetooth-väyliä.

1. Avaa komentorivi projektin kansiossa (paina kansiossa `Shift` + hiiren oikea painike ➔ *"Avaa PowerShell-ikkuna täällä"* tai *"Avaa terminaalissa"*).
2. Asenna kaikki tarvittavat kirjastot komennolla:
   ```bash
   pip install -r requirements.txt
   ```
3. Voit asentaa paketit myös vaihtoehtoisesti suoraan nimillä:
   ```bash
   pip install PyQt5 pyvista pyvistaqt numpy pyserial bleak markdown
   ```

---

## 4. Digitaalisen Kaksosen käynnistys

### Tapa 1: Pika-aloitus Windowsissa (Helpoin – Yhdellä klikkauksella)
Projektin pääkansiossa on valmis Windows-käynnistystiedosto:
👉 **Kaksoisnapsauta tiedostoa: `run_digital_twin.bat`**

Ohjelmisto aukeaa heti itsenäiseen 3D-ikkunaan!

### Tapa 2: Komentoriviltä
```bash
cd digital_twin
python main.py
```

> [!NOTE]
> **Simulaation käyttö ilman robottia:**  
> Ohjelma käynnistyy oletuksena turvalliseen **OFFLINE (Simulaatio)** -tilaan. Voit heti suunnitella liikeratoja, testata törmäyksiä, kokeilla laviointivelhoa ja pyörittää 3D-mallia ilman mitään fyysisiä kaapeleita tai lisälaitteita.

---

## 5. Fyysisen Arduinon ohjelmointi (Kun kytket oikean robotin)

1. Kytke Arduino PC:n USB-porttiin.
2. Avaa Arduino IDE ja valitse valikosta: `File` ➔ `Open...`
3. Avaa projektikansiosta tiedosto:  
   `arduino_firmware/arduino_arm_controller/arduino_arm_controller.ino`
4. Valitse ylävalikosta:
   - **Tools ➔ Board**: Valitse korttisi (esim. `Arduino Uno` tai `Arduino Mega 2560`)
   - **Tools ➔ Port**: Valitse oikea sarjaportti (esim. `COM3`, `COM4` tms.)
5. Paina pyöreää nuolipainiketta: **Upload** (Lataa koodi Arduinoon).
6. Avaa nyt tietokoneella **Robot OLP Studio**:
   - Valitse yläpalkista työtila: **`Layout & Connections`**
   - Valitse yhteystapa: **`USB (Sarjaportti)`** tai langaton **`Bluetooth (BLE)`**
   - Paina vihreää **`Yhdistä (Online)`** -painiketta.
7. Robotti on nyt valmis reaaliaikaiseen ajoon!

---

## 6. Vianmääritys ja usein kysytyt kysymykset

| Ongelma | Syy | Ratkaisu |
| :--- | :--- | :--- |
| `'python' ei tunnisteta sisäiseksi tai ulkoiseksi komennoksi` | Pythonia asennettaessa ei valittu `Add Python to PATH`. | Avaa Python-asennusohjelma uudelleen, valitse *Modify* ja varmista, että *Add Python to PATH* on valittuna. |
| `ModuleNotFoundError: No module named 'PyQt5'` | Python-kirjastot puuttuvat. | Aja komentorivillä: `pip install -r requirements.txt`. |
| Sarjaportti ei löydy Digital Twinissä | USB-kaapeli irti tai Arduino IDE:n Serial Monitor on auki. | Sulje Arduino IDE:n sarjamonitori (vain yksi ohjelma voi käyttää porttia kerrallaan) ja paina Digital Twinissä *Etsi portit*. |
| Servot liikkuvat väärään suuntaan | Servomoottorin fyysinen asennuskulma peilikuvana. | Laita ruksi ruutuun kyseisen akselin kohdalla: **`Inv`** (kääntää liikesuunnan peilikuvaksi). |

---

*Robot OLP Studio 2.2 • 6-DOF Industrial Twin • Marraskuu 2026*
