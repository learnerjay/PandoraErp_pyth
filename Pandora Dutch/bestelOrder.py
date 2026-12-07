from login import hoofdMenu
import sys, datetime
from PyQt5.QtCore import Qt, QAbstractTableModel, QRegExp, QSize
from PyQt5.QtGui import QFont, QPixmap, QIcon, QRegExpValidator, QColor, QImage
from PyQt5.QtWidgets import  QDialog, QLabel, QGridLayout, QPushButton, QLineEdit,\
     QWidget, QMessageBox, QTableView, QVBoxLayout, QComboBox, QStyledItemDelegate,\
     QSpinBox, QCheckBox
from sqlalchemy import (Table, Column, Integer, String, MetaData, create_engine,\
                        Float, Boolean, ForeignKey, select, insert, update, delete, and_, func)
from sqlalchemy.exc import IntegrityError
import logging
logger = logging.getLogger(__name__)

def windowSluit(self, m_email):
    logger.warning(">>> Entering windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    self.close()
    hoofdMenu(m_email)
    logger.debug("<<< Exiting windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})

def bestGelukt():
    logger.warning(">>> Entering bestGelukt()", extra={"event.action": "bestGelukt"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Information)
    msg.setText('Betaling heeft plaatsgevonden\nBestelling wordt in behandeling genomen!')
    msg.setWindowTitle('Bestellingen')               
    logger.debug("bestGelukt(): msg → %s", msg, extra={"event.action": "bestGelukt"})
    msg.exec_()
    logger.debug("<<< Exiting bestGelukt()", extra={"event.action": "bestGelukt"})
    
def betMislukt():
    logger.warning(">>> Entering betMislukt()", extra={"event.action": "betMislukt"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Betaling is niet gelukt\nbetaling opnieuw uitvoeren!')
    msg.setWindowTitle('Betalingen')               
    logger.debug("betMislukt(): msg → %s", msg, extra={"event.action": "betMislukt"})
    msg.exec_()
    logger.debug("<<< Exiting betMislukt()", extra={"event.action": "betMislukt"})
    
def betGelukt():
    logger.warning(">>> Entering betGelukt()", extra={"event.action": "betGelukt"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Information)
    msg.setText('Betaling is geslaagd!')
    msg.setWindowTitle('Betalingen')               
    logger.debug("betGelukt(): msg → %s", msg, extra={"event.action": "betGelukt"})
    msg.exec_()
    logger.debug("<<< Exiting betGelukt()", extra={"event.action": "betGelukt"})
  
def ongInvoer():
    logger.warning(">>> Entering ongInvoer()", extra={"event.action": "ongInvoer"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Foutieve invoer\nzoekterm opnieuw invoeren a.u.b.!')
    msg.setWindowTitle('Artikelen opvragen')               
    logger.debug("ongInvoer(): msg → %s", msg, extra={"event.action": "ongInvoer"})
    msg.exec_()
    logger.debug("<<< Exiting ongInvoer()", extra={"event.action": "ongInvoer"})
    
def geenRecord():
    logger.warning(">>> Entering geenRecord()", extra={"event.action": "geenRecord"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Geen record gevonden\nmaak een andere selektie a.u.b.!')
    msg.setWindowTitle('Artikelen opvragen')               
    logger.debug("geenRecord(): msg → %s", msg, extra={"event.action": "geenRecord"})
    msg.exec_() 
    logger.debug("<<< Exiting geenRecord()", extra={"event.action": "geenRecord"})
    
def geenRegels():
    logger.warning(">>> Entering geenRegels()", extra={"event.action": "geenRegels"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Nog geen lopende bestelling aanwezig\neerst bestellen a.u.b.!')
    msg.setWindowTitle('Bestellen')               
    logger.debug("geenRegels(): msg → %s", msg, extra={"event.action": "geenRegels"})
    msg.exec_()
    logger.debug("<<< Exiting geenRegels()", extra={"event.action": "geenRegels"})
    
def foutPostcode():
    logger.warning(">>> Entering foutPostcode()", extra={"event.action": "foutPostcode"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Onjuiste postcode en / of huisnummer ingebracht\nof onjuiste combinatie van postcode en huisnummer!')
    msg.setWindowTitle('Postcode')               
    logger.debug("foutPostcode(): msg → %s", msg, extra={"event.action": "foutPostcode"})
    msg.exec_()
    logger.debug("<<< Exiting foutPostcode()", extra={"event.action": "foutPostcode"})
    return(False)
   
def negVoorraad(maant):
    logger.warning(">>> Entering negVoorraad(maant=%s)", maant, extra={"event.action": "negVoorraad", "logrite.maant": maant})
    msg = QMessageBox()
    msg.setStyleSheet("font: 10pt Arial; color: black;  background-color: gainsboro")
    #msg.setStyleSheet("font: italic 10pt Arial; color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Critical)
    msg.setText('Er is een tekort van '+str(int(maant))+' op de voorraad\nDe bestelling kan niet worden uitgevoerd, sorry!')
    msg.setWindowTitle('Voorraad onvoldoende')
    logger.debug("negVoorraad(maant=%s): msg → %s", maant, msg, extra={"event.action": "negVoorraad", "logrite.maant": maant})
    msg.exec_()
    logger.debug("<<< Exiting negVoorraad(maant=%s)", maant, extra={"event.action": "negVoorraad", "logrite.maant": maant})
    
def foutAlert(e):
    logger.warning(">>> Entering foutAlert(e=%s)", e, extra={"event.action": "foutAlert", "logrite.e": e})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Critical)
    msg.setText('\n\nEr heeft zich een fout voorgedaan.\nGeef foutmelding door aan Systeembeheer.\nDruk op OK om programma af te sluiten!\n\nFoutmelding: '+str(e))
    msg.setWindowTitle('Systeemfout')
    logger.debug("foutAlert(e=%s): msg → %s", e, msg, extra={"event.action": "foutAlert", "logrite.e": e})
    msg.exec_()
    logger.debug("<<< Exiting foutAlert(e=%s)", e, extra={"event.action": "foutAlert", "logrite.e": e})
    
def info():
    logger.warning(">>> Entering info()", extra={"event.action": "info"})
    class Widget(QDialog):
        def __init__(self):
            logger.warning(">>> Entering __init__()", extra={"event.action": "__init__"})
            QDialog.__init__(self)
            self.setWindowTitle("Informatie bestelprocedure")
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
            self.setFont(QFont("Arial", 10))
            grid = QGridLayout()
            logger.debug("__init__(): grid → %s", grid, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s): grid → %s", self, grid, extra={"event.action": "__init__"})
            grid.setSpacing(20)
            
            logo = QLabel()
            logger.debug("__init__(): logo → %s", logo, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s): logo → %s", self, logo, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/logo.jpg')
            logger.debug("__init__(): pixmap → %s", pixmap, extra={"event.action": "__init__"})
            logo.setPixmap(pixmap)
            grid.addWidget(logo , 0, 3, 1, 1, Qt.AlignRight)
            
            lblinfo = QLabel('Uitleg over bestellingen')
            grid.addWidget(lblinfo, 0, 0, 1, 4, Qt.AlignCenter)
            lblinfo.setStyleSheet("color:rgb(45, 83, 115); font: 25pt Comic Sans MS")
            logger.debug("__init__(self=%s): lblinfo → %s", self, lblinfo, extra={"event.action": "__init__"})
        
            lbl = QLabel()
            logger.debug("__init__(): lbl → %s", lbl, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/verbinding.jpg')
            lbl.setPixmap(pixmap)
            logger.debug("__init__(self=%s): lbl → %s", self, lbl, extra={"event.action": "__init__"})
            grid.addWidget(lbl, 0, 0)
            logger.debug("<<< Exiting __init__()", extra={"event.action": "__init__"})
            lblinfo = QLabel(
        '''
        Kies op het artikelscherm de rij met het gewenste artikel. 
        Klik vervolgens met de muis op het eerste veld. 
        Deze actie opent een bestelscherm.
        Op dit bestelscherm zijn de gegevens van het gekozen produkt te zien,
        zoals prijs en omschrijving en tevens een verkleinde afbeelding.
        Tevens zijn een 3 tal knoppen zichtbaar. Foto, Bestellen en Winkelwagen.
        Met Foto wordt een vergrote afbeelding van het produkt getoond.
        Voor bestellen het bestelaantal invullen en met knop "Bestellen" wordt
        het produkt aan de winkelwagen toegevoegd. De inhoud van de winkelwagen 
        is altijd met de knop winkelwagen op te vragen.
        Tevens kun je hier de aantallen nog wijzigen, met op 0 stellen wordt het
        desbetreffende produkt verwijderd. Klikken op eerste veld van betreffend
        produkt, aantal wijzigen en de knop "Aanpassen" klikken.
        Indien de selektie akkoord is, kun je onder in het scherm eventueel een 
        alternatief verzendadres opgeven. Geef hier naam, postcode en huisnummer in. 
        De straat- en plaatsnaam wordt door het systeem ingevuld.
        Indien verzendadres niet wordt ingevuld worden de goederen naar het
        factuuradres verzonden.
        
        Vervolgens druk je op de knop "Bereken gegevens".
        Hierna worden alle bedragen en overige gegevens weergegeven.
        Na het plaatsen van het vinkje voor het accepteren van de algemene
        voorwaarden wordt de betaalknop aktief en kun je verder naar afrekenen.
        De volgorde van Berekening gegevens en Akkoord algemene voorwaarden is belangrijk.\t
        Zolang betaling niet daadwerkelijk heeft plaatsgevonden, kunnen nog aanpassingen
        worden uitgevoerd. Sluit en heropen hiertoe het bestelscherm.
        De volgende betaalmethoden zijn mogelijk:
        iDeal via alle banken in Nederland.
        Creditcard via Visa, American Express of Maestro/Mastercard.
        Tevens kan voor PayPal worden gekozen of voor Afterpay. Voor Afterpay wordt
        echter een extra vergoeding berekend van Euro 2,50 voor verzekering en kosten.
        Na gelukte betaling wordt de bestelling in behandeling genomen.
        ''')
                
            grid.addWidget(lblinfo, 1, 0, 1, 4, Qt.AlignCenter)
            lblinfo.setStyleSheet("font: 10pt Comic Sans MS; color: black ; background-color: #D9E1DF") 
            
            cancelBtn = QPushButton('Sluiten')
            cancelBtn.clicked.connect(self.close)  
            
            grid.addWidget(cancelBtn,  3, 0, 1, 4, Qt.AlignRight)
            cancelBtn.setFont(QFont("Arial",10))
            cancelBtn.setFixedWidth(90)
            cancelBtn.setStyleSheet("color: black;  background-color: gainsboro")
            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 3, 0, 1, 4, Qt.AlignCenter)
            
            self.setLayout(grid)
            self.setMinimumWidth(650)
            self.setGeometry(550, 50, 900, 150)
            
    window = Widget()
    window.exec_()
    
def refresh(m_email, self, btnStatus, e1, e2, e3, e4, e5, e6, klmail):
    logger.warning(">>> Entering refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s)", btnStatus, e1, e2, e3, e4, e5, e6, klmail, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    metadata = MetaData() 
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): metadata → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, metadata, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    webbestellingen = Table('webbestellingen', metadata,
        Column('webID', Integer, primary_key=True),
        Column('artikelID', ForeignKey('artikelen.artikelID')),
        Column('email', String),
        Column('aantal', Float),
        Column('stukprijs', Float),
        Column('subtotaal', Float),
        Column('btw', Float),
        Column('postcode', String),
        Column('huisnummer', String),
        Column('toevoeging', String),
        Column('voornaam', String),
        Column('tussenvoegsel', String),
        Column('achternaam', String))
    params_finance = Table('params_finance', metadata,
        Column('financeID', Integer, primary_key=True),
        Column('factor', Float),
        Column('amount', Float))
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): engine → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, engine, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    con = engine.connect()
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): con → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, con, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    btwsel = select([params_finance]).where(params_finance.c.financeID == 1)
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): btwsel → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, btwsel, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    rpbtw = con.execute(btwsel).first()
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): rpbtw → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, rpbtw, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    btwperc = rpbtw[1]
    selweb = select([webbestellingen]).where(webbestellingen.c.email == m_email).order_by(webbestellingen.c.artikelID)
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): selweb → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, selweb, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    rpweb = con.execute(selweb)
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): rpweb → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, rpweb, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    subtot = 0
    btwsub = 0
    logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): btwsub → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, btwsub, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    for row in rpweb:
        subtot = subtot+row[3]*row[4]
        btwsub = (subtot*btwperc)/(1+btwperc)
        updw = update(webbestellingen).where(and_(webbestellingen.c.email == m_email,\
             webbestellingen.c.artikelID == row[1])).values(subtotaal = subtot, btw = btwsub,\
             voornaam=e1, tussenvoegsel=e2, achternaam=e3, postcode=e4, huisnummer=e5,\
             toevoeging=e6)
        logger.debug("refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s): updw → %s", btnStatus, e1, e2, e3, e4, e5, e6, klmail, updw, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
        con.execute(updw)
    btnStatus = True
    self.close()
    showBasket(m_email,  self, btnStatus, klmail, subtot, btwsub)
    logger.debug("<<< Exiting refresh(m_email=<redacted>,btnStatus=%s,e1=%s,e2=%s,e3=%s,e4=%s,e5=%s,e6=%s,klmail=%s)", btnStatus, e1, e2, e3, e4, e5, e6, klmail, extra={"event.action": "refresh", "logrite.btnStatus": btnStatus, "logrite.e1": e1, "logrite.e2": e2, "logrite.e3": e3, "logrite.e4": e4, "logrite.e5": e5, "logrite.e6": e6, "logrite.klmail": klmail})
    
def writeVal(valint , rpweb, self):
    logger.warning(">>> Entering writeVal(valint=%s,rpweb=%s)", valint, rpweb, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    metadata = MetaData()
    logger.debug("writeVal(valint=%s,rpweb=%s): metadata → %s", valint, rpweb, metadata, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    webbestellingen = Table('webbestellingen', metadata,
        Column('webID', Integer, primary_key=True),
        Column('artikelID', ForeignKey('artikelen.artikelID')),
        Column('email', String),
        Column('aantal', Float),
        Column('stukprijs', Float))
    artikelen = Table('artikelen', metadata,
        Column('artikelID', Integer, primary_key=True),
        Column('reserveringsaldo', Float))
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("writeVal(valint=%s,rpweb=%s): engine → %s", valint, rpweb, engine, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    con = engine.connect()
    logger.debug("writeVal(valint=%s,rpweb=%s): con → %s", valint, rpweb, con, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    if valint == 0:
        tekst = "Aantal is 0, de bestelregel is verwijderd"
        logger.debug("writeVal(valint=%s,rpweb=%s): tekst → %s", valint, rpweb, tekst, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
        delart = delete(webbestellingen).where(webbestellingen.c.webID == rpweb[6])
        logger.debug("writeVal(valint=%s,rpweb=%s): delart → %s", valint, rpweb, delart, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
        con.execute(delart)
    else:
        updbest = update(webbestellingen).where(webbestellingen.c.webID == rpweb[6]).\
            values(aantal = valint)
        logger.debug("writeVal(valint=%s,rpweb=%s): updbest → %s", valint, rpweb, updbest, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
        con.execute(updbest)
    updart = update(artikelen).where(artikelen.c.artikelID == rpweb[7]).\
            values(reserveringsaldo = artikelen.c.reserveringsaldo + valint - rpweb[9])
    logger.debug("writeVal(valint=%s,rpweb=%s): updart → %s", valint, rpweb, updart, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    con.execute(updart)
    tekst = 'Bestelaantal is aangepast naar '+str(valint)+'.'
    self.close()
    msg = QMessageBox()
    logger.debug("writeVal(valint=%s,rpweb=%s): msg → %s", valint, rpweb, msg, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Information)
    msg.setText(tekst)
    msg.setWindowTitle('Bestelaantal')
    logger.debug("writeVal(valint=%s,rpweb=%s,self=%s): msg → %s", valint, rpweb, self, msg, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    msg.exec_()
    logger.debug("<<< Exiting writeVal(valint=%s,rpweb=%s)", valint, rpweb, extra={"event.action": "writeVal", "logrite.valint": valint, "logrite.rpweb": rpweb})
    
def invoerOK(mbedrag, mrek, martnr, mhoev, movbestnr, m_email, klmail):
    logger.warning(">>> Entering invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s)", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Information)
    logger.debug("invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s): msg → %s", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, msg, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
    mdag =  str(datetime.datetime.now())[0:10]
    logger.debug("invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s): mdag → %s", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, mdag, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
    if mbedrag < 0:
        msg.setText('Creditrecord aangemaakt voor klant!\n'+klmail+' € '+'{:12.2f}'.format(mbedrag,2))
        metadata = MetaData()              
        logger.debug("invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s): metadata → %s", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, metadata, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
        webretouren = Table('webretouren', metadata,
            Column('retourID', Integer(), primary_key=True),
            Column('e_mail', String),
            Column('bedrag', Float),
            Column('rekening', String),
            Column('artikelID', Integer),
            Column('aantal', Float),
            Column('ordernummer', Integer),
            Column('boeking', String))
        engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
        logger.debug("invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s): engine → %s", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, engine, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
        con = engine.connect()
        logger.debug("invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s): con → %s", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, con, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
        try:
            retournr=(con.execute(select([func.max(webretouren.c.retourID,\
                            type_=Integer)])).scalar())
            retournr += 1
        except:
            logger.error("Exception in invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s)", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, exc_info=True, extra={"event.action": "invoerOK", "event.category": "process", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
            retournr = 1
        insret = insert(webretouren).values(retourID = retournr, e_mail = klmail,\
              bedrag = mbedrag, rekening = mrek, artikelID = martnr, aantal = mhoev,\
              ordernummer = movbestnr, boeking = mdag)
        logger.debug("invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s): insret → %s", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, insret, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
        con.execute(insret)
    msg.setWindowTitle('Retourboeking maken')
    msg.exec_()
    logger.debug("<<< Exiting invoerOK(mbedrag=%s,mrek=%s,martnr=%s,mhoev=%s,movbestnr=%s,m_email=<redacted>,klmail=%s)", mbedrag, mrek, martnr, mhoev, movbestnr, klmail, extra={"event.action": "invoerOK", "logrite.mbedrag": mbedrag, "logrite.mrek": mrek, "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.movbestnr": movbestnr, "logrite.klmail": klmail})
    
def maak11proef(basisnr):
   logger.warning(">>> Entering maak11proef(basisnr=%s)", basisnr, extra={"event.action": "maak11proef", "logrite.basisnr": basisnr})
   basisnr = str(basisnr)
   basisnr = str((int(basisnr[0:8]))+int(1))
   logger.debug("maak11proef(basisnr=%s): basisnr → %s", basisnr, basisnr, extra={"event.action": "maak11proef", "logrite.basisnr": basisnr})
   total = 0
   logger.debug("maak11proef(basisnr=%s): total → %s", basisnr, total, extra={"event.action": "maak11proef", "logrite.basisnr": basisnr})
   for i in range(int(8)):
       total += int(basisnr[i])*(int(9)-i)
   checkdigit = total % 11
   if checkdigit == 10:
            checkdigit = 0
   basisuitnr = basisnr+str(checkdigit)
   logger.debug("maak11proef(basisnr=%s): basisuitnr → %s", basisnr, basisuitnr, extra={"event.action": "maak11proef", "logrite.basisnr": basisnr})
   logger.debug("<<< Exiting maak11proef(basisnr=%s)", basisnr, extra={"event.action": "maak11proef", "logrite.basisnr": basisnr})
   return basisuitnr
    
def showFoto(fotopad):
      logger.warning(">>> Entering showFoto(fotopad=%s)", fotopad, extra={"event.action": "showFoto", "logrite.fotopad": fotopad})
      class Widget(QDialog):
          def __init__(self, parent=None):
              super(Widget, self).__init__(parent)
              self.setWindowTitle("Afbeelding Webartikel")
              self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
              self.setFont(QFont('Arial', 10))
              pixmap = QPixmap(fotopad)
              lbl21 = QLabel()
              lbl21.setPixmap(pixmap)
              grid = QGridLayout()
              grid.setSpacing(20)
              grid.addWidget(lbl21 , 0, 1)
              self.setLayout(grid)
              self.setGeometry(300, 200, 150, 150)
      win = Widget()
      win.exec_()
        
def invoerBasket(martnr, martomschr, mhoev, verkprijs):
    logger.warning(">>> Entering invoerBasket(martnr=%s,martomschr=%s,mhoev=%s,verkprijs=%s)", martnr, martomschr, mhoev, verkprijs, extra={"event.action": "invoerBasket", "logrite.martnr": martnr, "logrite.martomschr": martomschr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
    if mhoev == 1:
        ww = ' is '
    else:
        ww = ' zijn '
        logger.debug("invoerBasket(martnr=%s,martomschr=%s,mhoev=%s,verkprijs=%s): ww → %s", martnr, martomschr, mhoev, verkprijs, ww, extra={"event.action": "invoerBasket", "logrite.martnr": martnr, "logrite.martomschr": martomschr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Information)
    msg.setText('Er'+ww+str(int(mhoev))+' st. '+martomschr+'\nartikelnummer: '+str(martnr)+'\nin de winkelwagen geplaatst!')
    msg.setWindowTitle('Inhoud winkelwagen')
    logger.debug("invoerBasket(martnr=%s,martomschr=%s,mhoev=%s,verkprijs=%s): msg → %s", martnr, martomschr, mhoev, verkprijs, msg, extra={"event.action": "invoerBasket", "logrite.martnr": martnr, "logrite.martomschr": martomschr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
    msg.exec_() 
    logger.debug("<<< Exiting invoerBasket(martnr=%s,martomschr=%s,mhoev=%s,verkprijs=%s)", martnr, martomschr, mhoev, verkprijs, extra={"event.action": "invoerBasket", "logrite.martnr": martnr, "logrite.martomschr": martomschr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
           
def verwerkArtikel(martnr,retstat, m_email, mhoev, self, klmail):
    logger.warning(">>> Entering verwerkArtikel(martnr=%s,retstat=%s,m_email=<redacted>,mhoev=%s,klmail=%s)", martnr, retstat, mhoev, klmail, extra={"event.action": "verwerkArtikel", "logrite.martnr": martnr, "logrite.retstat": retstat, "logrite.mhoev": mhoev, "logrite.klmail": klmail})
    if retstat:
        if not mhoev.text():
            return
        mhoev = float(str(mhoev.text()))
        mhoev = -mhoev
    else:
        if not mhoev:
            logger.debug("<<< Exiting verwerkArtikel(martnr=%s,retstat=%s,m_email=<redacted>,mhoev=%s,klmail=%s)", martnr, retstat, mhoev, klmail, extra={"event.action": "verwerkArtikel", "logrite.martnr": martnr, "logrite.retstat": retstat, "logrite.mhoev": mhoev, "logrite.klmail": klmail})
            return
        mhoev = float(str(mhoev))
    mjaar = int(str(datetime.datetime.now())[0:4])
    metadata = MetaData()              
    artikelen = Table('artikelen', metadata,
        Column('artikelID', Integer(), primary_key=True),
        Column('artikelomschrijving', String),
        Column('artikelprijs', Float),
        Column('art_voorraad', Float),
        Column('mutatiedatum', String),
        Column('jaarverbruik_1', Float),
        Column('jaarverbruik_2', Float),
        Column('reserveringsaldo', Float))
    accounts = Table('accounts', metadata,
        Column('accountID', Integer(), primary_key=True),
        Column('email', String, nullable=False))
    klanten = Table('klanten', metadata,
        Column('klantID', Integer(), primary_key=True),
        Column('accountID', None, ForeignKey('accounts.accountID')),
        Column('rekening', String))
    orders_verkoop = Table('orders_verkoop', metadata,
        Column('ovbestelID', Integer, primary_key=True),
        Column('klantID', None, ForeignKey('klanten.klantID')),
        Column('ovbesteldatum', String),
        Column('datum_betaald', String),
        Column('bedrag', Float))
    orders_verkoop_artikelen = Table('orders_verkoop_artikelen', metadata,
        Column('ovaID', Integer, primary_key=True),
        Column('ovbestelID', None, ForeignKey('orders_verkoop.ovbestelID')),
        Column('artikelID', None, ForeignKey('artikelen.artikelID')),
        Column('ovaantal', Integer),
        Column('ovleverdatum', String),
        Column('verkoopprijs', Float),
        Column('regel', Integer),
        Column('retour', Float))
    params_finance = Table('params_finance', metadata,
        Column('financeID', Integer, primary_key=True),
        Column('factor', Float),
        Column('amount', Float))
    afdrachten = Table('afdrachten', metadata,
        Column('afdrachtID', Integer(), primary_key=True),
        Column('soort', String),
        Column('bedrag', Float),
        Column('boekdatum', String),
        Column('betaaldatum', String),
        Column('instantie', String),
        Column('werknemerID', Integer),
        Column('werknummerID', Integer),
        Column('werkorderID', Integer),
        Column('rekeningnummer', String),
        Column('periode', String),
        Column('ovbestelID', Integer))
    artikelmutaties = Table('artikelmutaties', metadata,
       Column('mutatieID', Integer, primary_key=True),
       Column('artikelID', None, ForeignKey('artikelen.artikelID')),
       Column('ovbestelID', None, ForeignKey('orders_verkoop.ovbestelID')),
       Column('hoeveelheid', Float),
       Column('boekdatum', String),
       Column('tot_mag_prijs', Float),
       Column('btw_hoog', Float),
       Column('regel', Integer))
                                       
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    con = engine.connect()
    selpar = select([params_finance]).order_by(params_finance.c.financeID)
    rppar = con.execute(selpar).fetchall()

    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    con = engine.connect()
    transaction = con.begin()
    try:
        if retstat:
            selpers = select([artikelen, accounts, klanten]).\
                where(and_(artikelen.c.artikelID == martnr, accounts.c.email\
                == klmail, klanten.c.accountID == accounts.c.accountID))
            rppers = con.execute(selpers).first()
        else:
            selpers = select([artikelen, accounts, klanten]).\
                where(and_(artikelen.c.artikelID == martnr, accounts.c.email\
                == m_email, klanten.c.accountID == accounts.c.accountID))
            rppers = con.execute(selpers).first()
        selmov = select([orders_verkoop]).where(and_(orders_verkoop.\
            c.ovbesteldatum == str(datetime.datetime.now())[0:10],\
            orders_verkoop.c.klantID == rppers[10]))
        rpmov = con.execute(selmov).first()
        
        if rpmov:
            movbestnr = rpmov[0]
            selao = select([orders_verkoop_artikelen]).where(and_(\
                  orders_verkoop_artikelen.c.artikelID == martnr,\
                  orders_verkoop_artikelen.c.ovbestelID == movbestnr))
            rpao = con.execute(selao).first()
        
        mboekd = str(datetime.datetime.now())[0:10]
        movlev = str(datetime.datetime.now()+datetime.timedelta(days=7))[0:10]
        
        if rpmov and not rpao:
            selreg = select([orders_verkoop_artikelen, orders_verkoop]).where(and_\
             (orders_verkoop_artikelen.c.ovbestelID == orders_verkoop.c.ovbestelID,\
             orders_verkoop.c.klantID == rppers[10],\
             orders_verkoop.c.ovbesteldatum == str(datetime.datetime.now())[0:10]))\
              .order_by(orders_verkoop_artikelen.c.regel.desc())
            rpreg = con.execute(selreg).first()
            if retstat == 0:
                mregel = rpreg[6]+1
                try:
                    movanr=(con.execute(select([func.max(orders_verkoop_artikelen\
                     .c.ovaID, type_=Integer)])).scalar())
                    movanr += 1
                except:
                    logger.error("Exception in verwerkArtikel(martnr=%s,retstat=%s,m_email=<redacted>,mhoev=%s,klmail=%s)", martnr, retstat, mhoev, klmail, exc_info=True, extra={"event.action": "verwerkArtikel", "event.category": "process", "logrite.martnr": martnr, "logrite.retstat": retstat, "logrite.mhoev": mhoev, "logrite.klmail": klmail})
                    movanr = 1
                insova = insert(orders_verkoop_artikelen).values(ovaID = movanr,\
                 ovbestelID = movbestnr, artikelID = rppers[0], ovaantal =\
                 mhoev, verkoopprijs = round(rppers[2]*(1+rppar[0][1])*(1+rppar[3][1]),2),\
                 regel = mregel, ovleverdatum = movlev)
                con.execute(insova)
            elif retstat == 1:
                mregel = rpreg[6]+1
                try:
                    movanr=(con.execute(select([func.max(orders_verkoop_artikelen\
                      .c.ovaID, type_=Integer)])).scalar())
                    movanr += 1
                except:
                    movanr = 1
                insova = insert(orders_verkoop_artikelen).values(ovaID = movanr,\
                 ovbestelID = movbestnr, artikelID = rppers[0], retour = mhoev,\
                 verkoopprijs = round(rppers[2]*(1+rppar[0][1])*(1+rppar[3][1]),2),\
                 regel = mregel, ovleverdatum = movlev)
                con.execute(insova)
            if mjaar%2 == 0:    
                ua = update(artikelen).where(artikelen.c.artikelID == martnr)\
                 .values(art_voorraad  = artikelen.c.art_voorraad - mhoev,\
                    reserveringsaldo = artikelen.c.reserveringsaldo - mhoev,\
                   mutatiedatum = mboekd, jaarverbruik_1 = artikelen.c.jaarverbruik_1 + mhoev)
                con.execute(ua)
            elif mjaar%2 == 1:
                ua = update(artikelen).where(artikelen.c.artikelID == martnr)\
                 .values(art_voorraad  = artikelen.c.art_voorraad - mhoev,\
                    reserveringsaldo = artikelen.c.reserveringsaldo - mhoev,\
                   mutatiedatum = mboekd, jaarverbruik_2 = artikelen.c.jaarverbruik_2 + mhoev)
                con.execute(ua)
        elif rpmov and rpao:
            selreg = select([orders_verkoop_artikelen, orders_verkoop]).where(and_\
              (orders_verkoop_artikelen.c.ovbestelID == orders_verkoop.c.ovbestelID,\
              orders_verkoop.c.klantID == rppers[10],\
              orders_verkoop.c.ovbesteldatum == str(datetime.datetime.now())[0:10]))\
              .order_by(orders_verkoop_artikelen.c.regel.desc())
            rpreg = con.execute(selreg).first()
            mregel = rpreg[6]
            selreg = select([orders_verkoop_artikelen, orders_verkoop]).where(and_\
             (orders_verkoop_artikelen.c.ovbestelID == orders_verkoop.c.ovbestelID,\
             orders_verkoop.c.klantID == rppers[10],\
             orders_verkoop.c.ovbesteldatum == str(datetime.datetime.now())[0:10]))\
              .order_by(orders_verkoop_artikelen.c.regel.desc())
            rpreg = con.execute(selreg).first()
            if retstat == 0:
                mregel = rpreg[6]
                movanr= rpao[0]
                updova = update(orders_verkoop_artikelen).where(and_\
                 (orders_verkoop_artikelen.c.artikelID == martnr,\
                   orders_verkoop_artikelen.c.ovaID == movanr)).\
                   values(ovaantal=orders_verkoop_artikelen.c.ovaantal+mhoev)
                con.execute(updova)
            elif retstat == 1:
                mregel = rpreg[6]
                movanr= rpao[0]
                updova = update(orders_verkoop_artikelen).where(and_\
                 (orders_verkoop_artikelen.c.artikelID == martnr,\
                   orders_verkoop_artikelen.c.ovaID == movanr)).\
                   values(retour=orders_verkoop_artikelen.c.retour+mhoev)
                con.execute(updova)
            if mjaar%2 == 0:    
                ua = update(artikelen).where(artikelen.c.artikelID == martnr)\
                 .values(art_voorraad  = artikelen.c.art_voorraad - mhoev,\
                 reserveringsaldo = artikelen.c.reserveringsaldo - mhoev,\
                   mutatiedatum = mboekd, jaarverbruik_1 = artikelen.c.jaarverbruik_1 + mhoev)
                con.execute(ua)
            elif mjaar%2 == 1:
                ua = update(artikelen).where(artikelen.c.artikelID == martnr)\
                 .values(art_voorraad  = artikelen.c.art_voorraad - mhoev,\
                     reserveringsaldo = artikelen.c.reserveringsaldo - mhoev,\
                   mutatiedatum = mboekd, jaarverbruik_2 = artikelen.c.jaarverbruik_2 + mhoev)
                con.execute(ua)
        else:
            try:
                movbestnr=(con.execute(select([func.max(orders_verkoop.c.ovbestelID,\
                    type_=Integer)])).scalar())
            except:
                movbestnr = 1
            movbestnr = int(maak11proef(movbestnr))
            insov = insert(orders_verkoop).values(ovbestelID=movbestnr,\
              klantID=rppers[10], ovbesteldatum=str(datetime.datetime.now())[0:10],\
              datum_betaald = str(datetime.datetime.now())[0:10])
            con.execute(insov)
            if retstat == 0:
                mregel = 1
                try:
                    movanr=(con.execute(select([func.max(orders_verkoop_artikelen\
                     .c.ovaID, type_=Integer)])).scalar())
                    movanr += 1
                except:
                    movanr = 1
                insova = insert(orders_verkoop_artikelen).values(ovaID = movanr,\
                 ovbestelID = movbestnr, artikelID = rppers[0], ovaantal =\
                 mhoev, verkoopprijs = round(rppers[2]*(1+rppar[0][1])*(1+rppar[3][1]),2),\
                 regel = mregel, ovleverdatum = movlev)
                con.execute(insova)
            elif retstat == 1:
                mregel = 1
                try:
                    movanr=(con.execute(select([func.max(orders_verkoop_artikelen\
                      .c.ovaID, type_=Integer)])).scalar())
                    movanr += 1
                except:
                    movanr = 1
                insova = insert(orders_verkoop_artikelen).values(ovaID = movanr,\
                 ovbestelID = movbestnr, artikelID = rppers[0], retour =\
                 mhoev, verkoopprijs = round(rppers[2]*(1+rppar[0][1])*(1+rppar[3][1]),2),\
                 regel = mregel, ovleverdatum = movlev)
                con.execute(insova)
            if mjaar%2 == 0:           
                ua = update(artikelen).where(artikelen.c.artikelID == martnr)\
                 .values(art_voorraad  = artikelen.c.art_voorraad - mhoev,\
                   reserveringsaldo = artikelen.c.reserveringsaldo - mhoev,\
                  mutatiedatum = mboekd, jaarverbruik_1 = artikelen.c.jaarverbruik_1 + mhoev)
                con.execute(ua)
            elif mjaar%2 == 1:                     
                ua = update(artikelen).where(artikelen.c.artikelID == martnr)\
                 .values(art_voorraad  = artikelen.c.art_voorraad - mhoev,\
                   reserveringsaldo = artikelen.c.reserveringsaldo - mhoev,\
                  mutatiedatum = mboekd, jaarverbruik_2 = artikelen.c.jaarverbruik_2 + mhoev)
                con.execute(ua)
        uov = update(orders_verkoop).where(and_(orders_verkoop.c.\
         ovbestelID == movbestnr, orders_verkoop_artikelen.c.ovbestelID == movbestnr,\
         orders_verkoop_artikelen.c.regel == mregel)).values(\
         bedrag = orders_verkoop.c.bedrag+\
         orders_verkoop_artikelen.c.verkoopprijs*mhoev+orders_verkoop_artikelen.c.verkoopprijs\
         *orders_verkoop_artikelen.c.retour)
        con.execute(uov)
        try:
            mafdrachtnr =(con.execute(select([func.max(afdrachten.c.afdrachtID,\
             type_=Integer)])).scalar())
            mafdrachtnr += 1
        except:
            mafdrachrnr = 1
        iafdr = insert(afdrachten).values(afdrachtID=mafdrachtnr,\
         soort = 'BTW afdracht 21%', instantie = 'Belastingdienst',\
         rekeningnummer = 'NL10 ABNA 9999999977', boekdatum = mboekd,\
         bedrag = mhoev*rppers[2]*(1+rppar[3][1])*(rppar[0][1]),\
         periode = mboekd[0:7], ovbestelID = movbestnr)
        con.execute(iafdr)
        try:
            mutatienr=(con.execute(select([func.max(artikelmutaties.c.mutatieID,\
              type_=Integer)])).scalar())
            mutatienr += 1
        except:
            mutatienr = 1
        insmut = insert(artikelmutaties).values(mutatieID=mutatienr,\
         artikelID=martnr,ovbestelID=movbestnr, hoeveelheid = -mhoev,\
         boekdatum=mboekd, tot_mag_prijs=rppers[2]*-mhoev,\
         btw_hoog = -mhoev*(rppers[2])*(1+rppar[3][1])*(rppar[0][1]),\
         regel = mregel)  
        con.execute(insmut) 
        mbedrag = mhoev*rppers[2]*(1+rppar[3][1])*(1+rppar[0][1]) 
        mrek = rppers[12]                           
        transaction.commit()
        if retstat and mhoev != 0:
            invoerOK(mbedrag, mrek, martnr, mhoev, movbestnr, m_email, klmail)
            self.close()
    except IntegrityError as e:
        logger.error("Exception in verwerkArtikel(martnr=%s,retstat=%s,m_email=<redacted>,mhoev=%s,klmail=%s): %s", martnr, retstat, mhoev, klmail, str(e), exc_info=True, extra={"event.action": "verwerkArtikel", "event.category": "process", "logrite.martnr": martnr, "logrite.retstat": retstat, "logrite.mhoev": mhoev, "logrite.klmail": klmail})
        transaction.rollback()
        foutAlert(e)
        sys.exit()
        
def vulBasket(martnr, m_email, mhoev, verkprijs, self):
    logger.warning(">>> Entering vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s)", martnr, mhoev, verkprijs, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
    mhoev = str(mhoev.text())
    logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): mhoev → %s", martnr, mhoev, verkprijs, mhoev, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
    if mhoev > '0':
        mhoev = float(mhoev)
        metadata = MetaData()              
        logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): metadata → %s", martnr, mhoev, verkprijs, metadata, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
        artikelen = Table('artikelen', metadata,
            Column('artikelID', Integer, primary_key=True),
            Column('artikelomschrijving', String),
            Column('reserveringsaldo', Float),
            Column('artikelprijs', Float),
            Column('art_voorraad', Float))
        webbestellingen = Table('webbestellingen', metadata,
            Column('webID', Integer, primary_key=True),
            Column('artikelID', ForeignKey('artikelen.artikelID')),
            Column('email', String),
            Column('aantal', Float),
            Column('stukprijs', Float))
        engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
        logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): engine → %s", martnr, mhoev, verkprijs, engine, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
        con = engine.connect()
        logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): con → %s", martnr, mhoev, verkprijs, con, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
        sel = select([artikelen]).where(artikelen.c.artikelID == martnr)
        logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): sel → %s", martnr, mhoev, verkprijs, sel, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
        rpart = con.execute(sel).first()
        logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): rpart → %s", martnr, mhoev, verkprijs, rpart, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
          
        if rpart[4] - rpart[2] >= mhoev:
            selw = select([webbestellingen]).where(and_(webbestellingen.c.artikelID == martnr,\
                        webbestellingen.c.email == m_email))
            logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): selw → %s", martnr, mhoev, verkprijs, selw, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
            rpw = con.execute(selw).first()
            logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): rpw → %s", martnr, mhoev, verkprijs, rpw, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
            if rpw:
                updweb = update(webbestellingen).where(and_(webbestellingen.c.artikelID == martnr,\
                               webbestellingen.c.email == m_email)).\
                  values(aantal = webbestellingen.c.aantal + mhoev)
                logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): updweb → %s", martnr, mhoev, verkprijs, updweb, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
                con.execute(updweb)                
            else:
                try:
                    webnr=con.execute(select([func.max(webbestellingen.c.webID,\
                                        type_=Integer)])).scalar()
                    webnr += 1
                except:
                    logger.error("Exception in vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s)", martnr, mhoev, verkprijs, exc_info=True, extra={"event.action": "vulBasket", "event.category": "process", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
                    webnr = 1
                insw = insert(webbestellingen).values(webID = webnr, artikelID = martnr, email = m_email,\
                               aantal = mhoev, stukprijs = verkprijs)
                logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): insw → %s", martnr, mhoev, verkprijs, insw, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
                con.execute(insw)
            selart = select([artikelen, webbestellingen]).where(and_(artikelen.c.artikelID == martnr, webbestellingen.c.email == m_email))
            logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): selart → %s", martnr, mhoev, verkprijs, selart, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
            rpart = con.execute(selart).first()
            updart = update(artikelen).where(artikelen.c.artikelID == martnr).values(reserveringsaldo = artikelen.c.reserveringsaldo + mhoev)
            logger.debug("vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s): updart → %s", martnr, mhoev, verkprijs, updart, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
            con.execute(updart)
            martomschr = rpart[1]
            invoerBasket(martnr, martomschr, mhoev, verkprijs)
            self.close()
        else:
            negVoorraad(rpart[4]-rpart[2])
            logger.debug("<<< Exiting vulBasket(martnr=%s,m_email=<redacted>,mhoev=%s,verkprijs=%s)", martnr, mhoev, verkprijs, extra={"event.action": "vulBasket", "logrite.martnr": martnr, "logrite.mhoev": mhoev, "logrite.verkprijs": verkprijs})
         
def showBasket(m_email, self, btnStatus, klmail, subtot, btwsub):
    logger.warning(">>> Entering showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s)", btnStatus, klmail, subtot, btwsub, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    metadata = MetaData()              
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): metadata → %s", btnStatus, klmail, subtot, btwsub, metadata, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    artikelen = Table('artikelen', metadata,
        Column('artikelID', Integer, primary_key=True),
        Column('artikelomschrijving', String),
        Column('thumb_artikel', String),
        Column('foto_artikel', String),
        Column('artikelprijs', Float),
        Column('art_eenheid', String(20)))
    webbestellingen = Table('webbestellingen', metadata,
        Column('webID', Integer, primary_key=True),
        Column('artikelID', ForeignKey('artikelen.artikelID')),
        Column('email', String),
        Column('aantal', Float),
        Column('stukprijs', Float),
        Column('subtotaal', Float),
        Column('btw', Float),
        Column('postcode', String),
        Column('huisnummer', String),
        Column('toevoeging', String),
        Column('voornaam', String),
        Column('tussenvoegsel', String),
        Column('achternaam', String))
    accounts = Table('accounts', metadata,
         Column('accountID', Integer(), primary_key=True),
         Column('email', String),
         Column('voornaam', String), 
         Column('tussenvoegsel', String),
         Column('achternaam', String),
         Column('postcode', String),
         Column('huisnummer', String),
         Column('toevoeging', String))
    param_finance = Table('params_finance', metadata,
        Column('financeID', Integer, primary_key=True),
        Column('factor', Float),
        Column('amount', Float))
     
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): engine → %s", btnStatus, klmail, subtot, btwsub, engine, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    con = engine.connect()
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): con → %s", btnStatus, klmail, subtot, btwsub, con, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    selbest = select([artikelen, webbestellingen]).where(and_(webbestellingen.c.email == m_email,\
                    webbestellingen.c.artikelID == artikelen.c.artikelID)).order_by(webbestellingen.c.artikelID)
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): selbest → %s", btnStatus, klmail, subtot, btwsub, selbest, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    rps = con.execute(selbest).fetchone()
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): rps → %s", btnStatus, klmail, subtot, btwsub, rps, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    selw = select([webbestellingen, accounts]).where(and_(webbestellingen.c.email == m_email,\
                 webbestellingen.c.email == accounts.c.email))
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): selw → %s", btnStatus, klmail, subtot, btwsub, selw, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    rpw = con.execute(selw).first()
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): rpw → %s", btnStatus, klmail, subtot, btwsub, rpw, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    postsel = select([params_finance]).where(params_finance.c.financeID == 9)
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): postsel → %s", btnStatus, klmail, subtot, btwsub, postsel, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    rppost = con.execute(postsel).first()
    logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): rppost → %s", btnStatus, klmail, subtot, btwsub, rppost, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
    if rps:
        rpsel = con.execute(selbest)
        logger.debug("showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s): rpsel → %s", btnStatus, klmail, subtot, btwsub, rpsel, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
        class MyWindow(QDialog):
            logger.debug("<<< Exiting showBasket(m_email=<redacted>,btnStatus=%s,klmail=%s,subtot=%s,btwsub=%s)", btnStatus, klmail, subtot, btwsub, extra={"event.action": "showBasket", "logrite.btnStatus": btnStatus, "logrite.klmail": klmail, "logrite.subtot": subtot, "logrite.btwsub": btwsub})
            def __init__(self, data_list, header):
                logger.warning(">>> Entering __init__(data_list=%s,header=%s)", data_list, header, extra={"event.action": "__init__", "logrite.data_list": data_list})
                QDialog.__init__(self)
                self.setWindowTitle('Inhoud winkelwagen')
                self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
                self.setWindowFlags(self.windowFlags()| Qt.WindowSystemMenuHint |
                                  Qt.WindowMinMaxButtonsHint)
                self.setFont(QFont('Arial', 10))
                
                grid = QGridLayout()
                logger.debug("__init__(data_list=%s,header=%s): grid → %s", data_list, header, grid, extra={"event.action": "__init__", "logrite.data_list": data_list})
                logger.debug("__init__(self=%s,data_list=%s,header=%s): grid → %s", self, data_list, header, grid, extra={"event.action": "__init__", "logrite.data_list": data_list})
                grid.setSpacing(20)
                
                table_model = MyTableModel(self, data_list, header)
                logger.debug("__init__(data_list=%s,header=%s): table_model → %s", data_list, header, table_model, extra={"event.action": "__init__", "logrite.data_list": data_list})
                table_view = QTableView()
                logger.debug("__init__(data_list=%s,header=%s): table_view → %s", data_list, header, table_view, extra={"event.action": "__init__", "logrite.data_list": data_list})
                logger.debug("__init__(self=%s,data_list=%s,header=%s): table_view → %s", self, data_list, header, table_view, extra={"event.action": "__init__", "logrite.data_list": data_list})
                table_view.setModel(table_model)
                font = QFont("Arial", 10)
                logger.debug("__init__(data_list=%s,header=%s): font → %s", data_list, header, font, extra={"event.action": "__init__", "logrite.data_list": data_list})
                table_view.setFont(font)
                table_view.resizeColumnsToContents()
                table_view.setSelectionBehavior(QTableView.SelectRows)
                table_view.setColumnWidth(2, 100)
                table_view.verticalHeader().setDefaultSectionSize(75)
                table_view.setItemDelegateForColumn(2, showImage(self))
                table_view.setColumnHidden(3,True)
                table_view.setColumnHidden(4,True)
                table_view.setColumnHidden(6,True)             
                table_view.setColumnHidden(7,True)
                table_view.setColumnHidden(8,True)
                table_view.setColumnHidden(13,True)
                table_view.setColumnHidden(14,True)
                table_view.setColumnHidden(15,True)
                table_view.setColumnHidden(16,True)
                table_view.setColumnHidden(17,True)
                table_view.setColumnHidden(18,True)
                table_view.clicked.connect(showSpinBox)
                
                grid.addWidget(table_view, 0, 0, 1, 6)
                               
                grid.addWidget(QLabel('Bezorgadres:      (wijzigen indien gewenst)'), 1, 0, 1 ,2)
                
                if rpw[7] == '':
                    e1 = QLineEdit(rpw[15])
                else:
                    e1 = QLineEdit(rpw[10])
                    logger.debug("__init__(data_list=%s,header=%s): e1 → %s", data_list, header, e1, extra={"event.action": "__init__", "logrite.data_list": data_list})
                e1.setFixedWidth(220)
                logger.debug("<<< Exiting __init__(data_list=%s,header=%s)", data_list, header, extra={"event.action": "__init__", "logrite.data_list": data_list})
                logger.debug("__init__(self=%s,data_list=%s,header=%s): e1 → %s", self, data_list, header, e1, extra={"event.action": "__init__", "logrite.data_list": data_list})
                e1.setFont(QFont("Arial",10))
                def textchange():
                    e1.setText(e1.text())
                e1.textChanged.connect(textchange)
                reg_ex = QRegExp("^.{1,30}$")
                input_validator = QRegExpValidator(reg_ex, e1)
                e1.setValidator(input_validator)
                grid.addWidget(QLabel('Voornaam'), 2, 0)
                grid.addWidget(e1, 2, 1)
                 
                if rpw[7] == '':
                    e2 = QLineEdit(rpw[16])
                else:
                    e2 = QLineEdit(rpw[11])
                e2.setFixedWidth(80)
                e2.setFont(QFont("Arial",10))
                def textchange():
                    e2.setText(e2.text())
                e2.textChanged.connect(textchange)
                reg_ex = QRegExp("^.{1,10}$")
                input_validator = QRegExpValidator(reg_ex, e2)
                e2.setValidator(input_validator)
                grid.addWidget(QLabel('Tussenvoegsel'), 2, 2)
                grid.addWidget(e2, 2, 3)
                
                if rpw[7] == '':
                    e3 = QLineEdit(rpw[17])
                else:
                    e3 = QLineEdit(rpw[12])               
                e3.setFixedWidth(250)
                e3.setFont(QFont("Arial",10))
                def textchange():
                    e3.setText(e3.text())
                e3.textChanged.connect(textchange)
                reg_ex = QRegExp("^.{1,50}$")
                input_validator = QRegExpValidator(reg_ex, e3)
                e3.setValidator(input_validator)
                grid.addWidget(QLabel('Achternaam'), 2, 4)
                grid.addWidget(e3, 2, 5)
                
                if rpw[7] == '':
                    e4 = QLineEdit(rpw[18])
                else:
                    e4 = QLineEdit(rpw[7])
                e4.setFixedWidth(80)
                e4.setFont(QFont("Arial",10))
                def textchange():
                    logger.warning(">>> Entering textchange()", extra={"event.action": "textchange"})
                    logger.debug("textchange(): e4 → %s", e4, extra={"event.action": "textchange"})
                    e4.setText(e4.text().upper())
                e4.textChanged.connect(textchange)
                reg_ex = QRegExp("^[0-9]{4}[A-Za-z]{2}$")
                input_validator = QRegExpValidator(reg_ex, e4)
                e4.setValidator(input_validator)
                grid.addWidget(QLabel('Postcode'), 3, 2)
                grid.addWidget(e4, 3, 3) 
        
                if rpw[7] == '':
                    e5 = QLineEdit(rpw[19])
                else:
                    e5 = QLineEdit(rpw[8])
                e5.setFixedWidth(80)
                e5.setFont(QFont("Arial",10))
                def textchange():
                    e5.setText(e5.text())
                e5.textChanged.connect(textchange)
                reg_ex = QRegExp("^[0-9]{1,5}$")
                input_validator = QRegExpValidator(reg_ex, e5)
                e5.setValidator(input_validator)
                grid.addWidget(e5, 3, 1)  #huisnummer
                grid.addWidget(QLabel('Toev.'), 3, 1, 1, 1, Qt.AlignCenter)
                
                if rpw[7] == '':
                    e6 = QLineEdit(rpw[20])
                else:
                    e6 = QLineEdit(rpw[9])
                e6.setFixedWidth(80)
                e6.setFont(QFont("Arial",10))
                def textchange():
                    e6.setText(e6.text())
                e6.textChanged.connect(textchange)
                reg_ex = QRegExp("^.{0,8}")
                input_validator = QRegExpValidator(reg_ex, e6)
                e6.setValidator(input_validator)
                grid.addWidget(e6, 3, 1, 1, 1, Qt.AlignRight)   #Toevoeging huisnummer
                              
                from postcode import checkpostcode
                postcStatus = True
                if rpw[7] == '':
                    mstrtpls = checkpostcode(rpw[18], int(rpw[19]))
                    if mstrtpls[0] == '':
                        postcStatus=foutPostcode()
                else:
                    mstrtpls = checkpostcode(rpw[7], int(rpw[8]))
                    if mstrtpls[0] == '':
                        postcStatus=foutPostcode()   
                            
                mfactsp = checkpostcode(rpw[18], int(rpw[19]))
                grid.addWidget(QLabel('Factuuradres: '+rpw[15]+' '+rpw[16]+' '+rpw[17]+',  '+mfactsp[0]+' '+rpw[19]+', '+rpw[18]+' '+mfactsp[1]+'.'), 4, 0, 1 ,4)
 
                freshBtn = QPushButton('Berekening\ngegevens')
                freshBtn.clicked.connect(lambda: refresh(m_email, self,\
                   btnStatus, e1.text(), e2.text(), e3.text(), e4.text(), e5.text(), e6.text(), klmail))

                freshBtn.setFont(QFont("Arial",10))
                freshBtn.setFixedWidth(120) 
                freshBtn.setStyleSheet("color: black;  background-color: gainsboro")
   
                grid.addWidget(freshBtn, 6, 5, 2, 1, Qt.AlignRight | Qt.AlignBottom)
                
                betaalBtn = QPushButton()
                betaalBtn.setIcon(QIcon('./images/logos/Betaal/afrekenen.png'))
                betaalBtn.setIconSize(QSize(90, 60))
                
                betaalBtn.setFixedWidth(100) 
                betaalBtn.setStyleSheet("color: black;  background-color: gainsboro")
                betaalBtn.clicked.connect(lambda: betaalBasket(m_email, klmail, factbedrag))
              
                grid.addWidget(betaalBtn, 6, 5, 2, 1, Qt.AlignLeft | Qt.AlignTop)
  
                sluitBtn = QPushButton('Sluiten')
                sluitBtn.clicked.connect(self.close)

                sluitBtn.setFont(QFont("Arial",10))
                sluitBtn.setFixedWidth(100) 
                sluitBtn.setStyleSheet("color: black;  background-color: gainsboro") 
                
                grid.addWidget(sluitBtn, 7, 4, 1, 1, Qt.AlignRight)
                
                helpBtn = QPushButton('Informatie')
                helpBtn.clicked.connect(lambda: help())

                helpBtn.setFont(QFont("Arial",10))
                helpBtn.setFixedWidth(100) 
                helpBtn.setStyleSheet("color: black;  background-color: gainsboro") 
                
                grid.addWidget(helpBtn, 7, 3, 1, 1, Qt.AlignRight)
                
                helpBtn = QPushButton('Informatie')
                helpBtn.clicked.connect(lambda: info())

                helpBtn.setFont(QFont("Arial",10))
                helpBtn.setFixedWidth(100) 
                helpBtn.setStyleSheet("color: black;  background-color: gainsboro") 
                
                grid.addWidget(helpBtn, 7, 3, 1, 1, Qt.AlignRight)
                
                betaalBtn.setEnabled(False)
                cBox = QCheckBox('Akkoord algemene voorwaarden')
                def cboxChange():
                    logger.warning(">>> Entering cboxChange()", extra={"event.action": "cboxChange"})
                    cBox = self.sender()
                    if (cBox.isChecked() and postcStatus and  btnStatus):
                        logger.debug("<<< Exiting cboxChange()", extra={"event.action": "cboxChange"})
                        logger.debug("cboxChange(): betaalBtn → %s", betaalBtn, extra={"event.action": "cboxChange"})
                        logger.debug("cboxChange(): cBox → %s", cBox, extra={"event.action": "cboxChange"})
                        betaalBtn.setEnabled(True)
                        cBox.setChecked(True)
                                                               
                cBox.toggled.connect(cboxChange)
   
                grid.addWidget(cBox, 4, 4, 1, 2)
                             
                grid.addWidget(QLabel(mstrtpls[0]), 3, 0)
                grid.addWidget(QLabel(mstrtpls[1]), 3, 4)
                
                postnl = rppost[2]
                factbedrag = subtot+postnl
                              
                grid.addWidget(QLabel('Som subtotalen:  '), 5, 0)
                grid.addWidget(QLabel('{:12.2f}'.format(subtot)), 5, 1, 1, 1, Qt.AlignRight)
                grid.addWidget(QLabel('Bedrag BTW 21%: '), 5 ,2, 1, 2)
                grid.addWidget(QLabel('{:12.2f}'.format(btwsub)), 5, 3, 1, 1, Qt.AlignRight)
                grid.addWidget(QLabel('Bezorgkosten PostNL: '), 6, 0)
                grid.addWidget(QLabel('{:12.2f}'.format(postnl)), 6, 1, 1, 1, Qt.AlignRight)
                grid.addWidget(QLabel('Totaal factuurbedrag: '), 7, 0)
                grid.addWidget(QLabel('{:12.2f}'.format(factbedrag)), 7, 1, 1, 1, Qt.AlignRight)
     
                grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 8, 0, 1, 6, Qt.AlignCenter)
                
                self.setLayout(grid)
                self.setGeometry(250, 50, 600, 900)
                                              
        class MyTableModel(QAbstractTableModel):
            def __init__(self, parent, mylist, header, *args):
                logger.warning(">>> Entering __init__(parent=%s,mylist=%s,header=%s)", parent, mylist, header, extra={"event.action": "__init__", "logrite.mylist": mylist})
                QAbstractTableModel.__init__(self, parent, *args)
                logger.debug("<<< Exiting __init__(parent=%s,mylist=%s,header=%s)", parent, mylist, header, extra={"event.action": "__init__", "logrite.mylist": mylist})
                self.mylist = mylist
                logger.debug("__init__(self=%s,parent=%s,mylist=%s,header=%s): self.mylist → %s", self, parent, mylist, header, self.mylist, extra={"event.action": "__init__", "logrite.mylist": mylist})
                self.header = header
                logger.debug("__init__(self=%s,parent=%s,mylist=%s,header=%s): self.header → %s", self, parent, mylist, header, self.header, extra={"event.action": "__init__", "logrite.mylist": mylist})
            def rowCount(self, parent):
                logger.warning(">>> Entering rowCount(parent=%s)", parent, extra={"event.action": "rowCount"})
                return len(self.mylist)
            def columnCount(self, parent):
                logger.warning(">>> Entering columnCount(parent=%s)", parent, extra={"event.action": "columnCount"})
                return len(self.mylist[0])
            def data(self, index, role):
                logger.warning(">>> Entering data(index=%s,role=%s)", index, role, extra={"event.action": "data", "logrite.index": index, "logrite.role": role})
                veld = self.mylist[index.row()][index.column()]
                logger.debug("data(index=%s,role=%s): veld → %s", index, role, veld, extra={"event.action": "data", "logrite.index": index, "logrite.role": role})
                if not index.isValid():
                    return None
                elif role == Qt.TextAlignmentRole and (type(veld) == float or type(veld) == int):
                    return Qt.AlignRight | Qt.AlignVCenter
                elif role != Qt.DisplayRole:
                    return None
                if type(veld) == float:
                    return '{:12.2f}'.format(veld)
                else:
                    logger.debug("<<< Exiting data(index=%s,role=%s)", index, role, extra={"event.action": "data", "logrite.index": index, "logrite.role": role})
                    return veld
            def headerData(self, col, orientation, role):
                logger.warning(">>> Entering headerData(col=%s,orientation=%s,role=%s)", col, orientation, role, extra={"event.action": "headerData", "logrite.col": col, "logrite.orientation": orientation, "logrite.role": role})
                if orientation == Qt.Horizontal and role == Qt.DisplayRole:
                    return self.header[col]
                logger.debug("<<< Exiting headerData(col=%s,orientation=%s,role=%s)", col, orientation, role, extra={"event.action": "headerData", "logrite.col": col, "logrite.orientation": orientation, "logrite.role": role})
                return None

        class showImage(QStyledItemDelegate):  
           def __init__(self, parent):
               logger.warning(">>> Entering __init__(parent=%s)", parent, extra={"event.action": "__init__"})
               QStyledItemDelegate.__init__(self, parent)
           def paint(self, painter, option, index):        
                logger.warning(">>> Entering paint(painter=%s,option=%s,index=%s)", painter, option, index, extra={"event.action": "paint", "logrite.painter": painter, "logrite.option": option, "logrite.index": index})
                painter.fillRect(option.rect,QColor(255,255,255))
                image = QImage(index.data())
                logger.debug("paint(painter=%s,option=%s,index=%s): image → %s", painter, option, index, image, extra={"event.action": "paint", "logrite.painter": painter, "logrite.option": option, "logrite.index": index})
                pixmap = QPixmap(image)
                logger.debug("paint(painter=%s,option=%s,index=%s): pixmap → %s", painter, option, index, pixmap, extra={"event.action": "paint", "logrite.painter": painter, "logrite.option": option, "logrite.index": index})
                pixmap.scaled(256,256) 
                logger.debug("<<< Exiting paint(painter=%s,option=%s,index=%s)", painter, option, index, extra={"event.action": "paint", "logrite.painter": painter, "logrite.option": option, "logrite.index": index})
                return(painter.drawPixmap(option.rect, pixmap))
 
        header = ['Artikelnr','Omschrijving', 'Thumb','Foto','ArtikelPrijs', 'Eenheid',\
                  'WebID','Artikelnr', 'email','Aantal','Stukprijs', 'Subtotaal', 'BTW',\
                  '','','','','','']
                          
        data_list=[]
        for row in rpsel:
            data_list += [(row)]
                          
        def showSpinBox(idx):
            logger.warning(">>> Entering showSpinBox(idx=%s)", idx, extra={"event.action": "showSpinBox", "logrite.idx": idx})
            artnr = idx.data()
            logger.debug("showSpinBox(idx=%s): artnr → %s", idx, artnr, extra={"event.action": "showSpinBox", "logrite.idx": idx})
            if idx.column() == 0 and not btnStatus:
               engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
               logger.debug("showSpinBox(idx=%s): engine → %s", idx, engine, extra={"event.action": "showSpinBox", "logrite.idx": idx})
               con = engine.connect()
               logger.debug("showSpinBox(idx=%s): con → %s", idx, con, extra={"event.action": "showSpinBox", "logrite.idx": idx})
               selweb = select([artikelen, webbestellingen]).where(and_(webbestellingen.c.artikelID == artnr,\
               webbestellingen.c.artikelID == artikelen.c.artikelID, webbestellingen.c.email == m_email))
               logger.debug("showSpinBox(idx=%s): selweb → %s", idx, selweb, extra={"event.action": "showSpinBox", "logrite.idx": idx})
               rpweb = con.execute(selweb).first()
               logger.debug("showSpinBox(idx=%s): rpweb → %s", idx, rpweb, extra={"event.action": "showSpinBox", "logrite.idx": idx})
               class MainWindow(QDialog):
                   logger.debug("<<< Exiting showSpinBox(idx=%s)", idx, extra={"event.action": "showSpinBox", "logrite.idx": idx})
                   def __init__(self):
                        QDialog.__init__(self)
                                                         
                        self.setWindowTitle("Aantal wijzigen")
                        self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
                        self.setFont(QFont('Arial', 10))
                        
                        grid = QGridLayout()
                        grid.setSpacing(20)
                        
                        lbl = QLabel()
                        pixmap = QPixmap('./images/logos/verbinding.jpg')
                        lbl.setPixmap(pixmap)
                        grid.addWidget(lbl , 0, 0, 1, 2)
            
                        logo = QLabel()
                        pixmap = QPixmap('./images/logos/logo.jpg')
                        logo.setPixmap(pixmap)
                        grid.addWidget(logo , 0, 0, 1, 2, Qt.AlignRight)
                        
                        self.qspin = QSpinBox()
                        self.qspin.setRange(0, 100)
                        self.qspin.setFrame(True)
                        self.qspin.setFont(QFont('Arial', 10))
                        self.qspin.setValue(int(rpweb[9]))
                        self.qspin.setFixedSize(40, 30)
                        self.qspin.setStyleSheet("color: black; font: bold;  background-color: gainsboro")
                        
                        def valuechange():
                           logger.warning(">>> Entering valuechange()", extra={"event.action": "valuechange"})
                           logger.debug("valuechange(): qspin → <redacted>", extra={"event.action": "valuechange"})
                           self.qspin.setValue(self.qspin.value())
                           logger.debug("<<< Exiting valuechange()", extra={"event.action": "valuechange"})
                                                                         
                        self.qspin.valueChanged.connect(valuechange)
                                                                 
                        grid.addWidget(QLabel('Wijzig bestelaantal van artikel\n'+str(rpweb[0])+' '+rpweb[1]), 2, 0, 1, 2)
                        
                        grid.addWidget(QLabel('Bestelaantal'), 3, 0, 1, 2, Qt.AlignCenter)
                        grid.addWidget(self.qspin, 3, 1)
                        
                        lblpic = QLabel()
                        pixmap = QPixmap(rpweb[2])
                        lblpic.setPixmap(pixmap)
                        grid.addWidget(lblpic , 3, 0, 2, 1)
                        
                        closeBtn = QPushButton('Sluiten')
                        closeBtn.clicked.connect(self.close)
                       
                        grid.addWidget(closeBtn, 4, 0, 1, 1, Qt.AlignRight)
                        closeBtn.setFont(QFont("Arial",10))
                        closeBtn.setFixedWidth(100) 
                        closeBtn.setStyleSheet("color: black;  background-color: gainsboro") 
                                                                                   
                        aanpBtn = QPushButton('Aanpassen')
                        aanpBtn.clicked.connect(lambda: writeVal(self.qspin.value(), rpweb, self))
                       
                        grid.addWidget(aanpBtn, 4, 1, 1, 1, Qt.AlignRight)
                        aanpBtn.setFont(QFont("Arial",10))
                        aanpBtn.setFixedWidth(100) 
                        aanpBtn.setStyleSheet("color: black;  background-color: gainsboro") 
                                                                          
                        grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 5, 0, 1, 2, Qt.AlignCenter)
                        
                        self.setLayout(grid)
                        self.setGeometry(900, 200, 100, 100)
                        self.setLayout(grid)
                                                
               mainWin = MainWindow()
               mainWin.exec_()
                  
        win = MyWindow(data_list, header)
        win.exec_()
    else:
        geenRegels()
         
def betaalBasket(m_email, klmail, factbedrag):
    logger.warning(">>> Entering betaalBasket(m_email=<redacted>,klmail=%s,factbedrag=%s)", klmail, factbedrag, extra={"event.action": "betaalBasket", "logrite.klmail": klmail, "logrite.factbedrag": factbedrag})
    metadata = MetaData()              
    logger.debug("betaalBasket(m_email=<redacted>,klmail=%s,factbedrag=%s): metadata → %s", klmail, factbedrag, metadata, extra={"event.action": "betaalBasket", "logrite.klmail": klmail, "logrite.factbedrag": factbedrag})
    webbestellingen = Table('webbestellingen', metadata,
        Column('webID', Integer, primary_key=True),
        Column('artikelID', ForeignKey('artikelen.artikelID')),
        Column('email', String),
        Column('aantal', Float))
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("betaalBasket(m_email=<redacted>,klmail=%s,factbedrag=%s): engine → %s", klmail, factbedrag, engine, extra={"event.action": "betaalBasket", "logrite.klmail": klmail, "logrite.factbedrag": factbedrag})
    con = engine.connect()
    logger.debug("betaalBasket(m_email=<redacted>,klmail=%s,factbedrag=%s): con → %s", klmail, factbedrag, con, extra={"event.action": "betaalBasket", "logrite.klmail": klmail, "logrite.factbedrag": factbedrag})
    selbest = select([webbestellingen]).where(webbestellingen.c.email == m_email)
    logger.debug("betaalBasket(m_email=<redacted>,klmail=%s,factbedrag=%s): selbest → %s", klmail, factbedrag, selbest, extra={"event.action": "betaalBasket", "logrite.klmail": klmail, "logrite.factbedrag": factbedrag})
    rps = con.execute(selbest).fetchone()
    logger.debug("betaalBasket(m_email=<redacted>,klmail=%s,factbedrag=%s): rps → %s", klmail, factbedrag, rps, extra={"event.action": "betaalBasket", "logrite.klmail": klmail, "logrite.factbedrag": factbedrag})
    if rps:
        class Widget(QDialog):
            logger.debug("<<< Exiting betaalBasket(m_email=<redacted>,klmail=%s,factbedrag=%s)", klmail, factbedrag, extra={"event.action": "betaalBasket", "logrite.klmail": klmail, "logrite.factbedrag": factbedrag})
            def __init__(self, parent=None):
                super(Widget, self).__init__(parent)
                self.setWindowTitle("Winkelwagen en betalen")
                self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
                self.setFont(QFont('Arial', 10))
                grid = QGridLayout()
                logger.debug("__init__(parent=%s): grid → %s", parent, grid, extra={"event.action": "__init__"})
                logger.debug("__init__(self=%s,parent=%s): grid → %s", self, parent, grid, extra={"event.action": "__init__"})
                grid.setSpacing(20)
                self.setLayout(grid)
                self.setGeometry(400, 100, 250, 150)
                lbl = QLabel()
                logger.debug("__init__(parent=%s): lbl → %s", parent, lbl, extra={"event.action": "__init__"})
                logger.debug("__init__(self=%s,parent=%s): lbl → %s", self, parent, lbl, extra={"event.action": "__init__"})
                pixmap = QPixmap('./images/logos/verbinding.jpg')
                logger.debug("__init__(parent=%s): pixmap → %s", parent, pixmap, extra={"event.action": "__init__"})
                lbl.setPixmap(pixmap)
                grid.addWidget(lbl , 0, 0, 1, 2)
                
                lblinfo = QLabel('Afrekenen\n€ '+'{:12.2f}'.format(factbedrag))
                logger.debug("__init__(parent=%s): lblinfo → %s", parent, lblinfo, extra={"event.action": "__init__"})
                grid.addWidget(lblinfo, 0, 2, 1, 2, Qt.AlignCenter)
                lblinfo.setStyleSheet("color: rgb(45, 83, 115); font: 18pt Comic Sans MS")
                logger.debug("__init__(self=%s,parent=%s): lblinfo → %s", self, parent, lblinfo, extra={"event.action": "__init__"})
                
                logo = QLabel()
                logger.debug("__init__(parent=%s): logo → %s", parent, logo, extra={"event.action": "__init__"})
                pixmap = QPixmap('./images/logos/logo.jpg')
                logo.setPixmap(pixmap)
                logger.debug("__init__(self=%s,parent=%s): logo → %s", self, parent, logo, extra={"event.action": "__init__"})
                grid.addWidget(logo , 0, 4, 1, 1, Qt.AlignRight)
                
                ideal = QLabel()
                logger.debug("__init__(parent=%s): ideal → %s", parent, ideal, extra={"event.action": "__init__"})
                pixmap = QPixmap('./images/logos/Betaal/iDEAL.png')
                ideal.setPixmap(pixmap.scaled(120, 120))
                logger.debug("__init__(self=%s,parent=%s): ideal → %s", self, parent, ideal, extra={"event.action": "__init__"})
                grid.addWidget(ideal, 1, 0, 1, 5, Qt.AlignCenter)
  
                ABNamroBtn = QPushButton()
                logger.debug("__init__(parent=%s): ABNamroBtn → %s", parent, ABNamroBtn, extra={"event.action": "__init__"})
                ABNamroBtn.clicked.connect(lambda: handler(m_email, self))
                ABNamroBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): ABNamroBtn → %s", self, parent, ABNamroBtn, extra={"event.action": "__init__"})
                grid.addWidget(ABNamroBtn, 2, 0)
                ABNamroBtn.setIcon(QIcon('./images/logos/Betaal/ABNAmro.png'))
                ABNamroBtn.setIconSize(QSize(90, 60))
                ABNamroBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                ASNBankBtn = QPushButton()
                logger.debug("__init__(parent=%s): ASNBankBtn → %s", parent, ASNBankBtn, extra={"event.action": "__init__"})
                ASNBankBtn.clicked.connect(lambda: handler(m_email, self))
                ASNBankBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): ASNBankBtn → %s", self, parent, ASNBankBtn, extra={"event.action": "__init__"})
                grid.addWidget(ASNBankBtn, 2, 1)
                ASNBankBtn.setIcon(QIcon('./images/logos/Betaal/ASNBank.png'))
                ASNBankBtn.setIconSize(QSize(90, 60))
                ASNBankBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                INGBtn = QPushButton()
                logger.debug("__init__(parent=%s): INGBtn → %s", parent, INGBtn, extra={"event.action": "__init__"})
                INGBtn.clicked.connect(lambda: handler(m_email, self))
                INGBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): INGBtn → %s", self, parent, INGBtn, extra={"event.action": "__init__"})
                grid.addWidget(INGBtn, 2, 2)
                INGBtn.setIcon(QIcon('./images/logos/Betaal/ING.png'))
                INGBtn.setIconSize(QSize(90, 60))
                INGBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                KnabBtn = QPushButton()
                logger.debug("__init__(parent=%s): KnabBtn → %s", parent, KnabBtn, extra={"event.action": "__init__"})
                KnabBtn.clicked.connect(lambda: handler(m_email, self))
                KnabBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): KnabBtn → %s", self, parent, KnabBtn, extra={"event.action": "__init__"})
                grid.addWidget(KnabBtn, 2, 3)
                KnabBtn.setIcon(QIcon('./images/logos/Betaal/Knab.png'))
                KnabBtn.setIconSize(QSize(90, 60))
                KnabBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                RabobankBtn = QPushButton()
                logger.debug("__init__(parent=%s): RabobankBtn → %s", parent, RabobankBtn, extra={"event.action": "__init__"})
                RabobankBtn.clicked.connect(lambda: handler(m_email, self))
                RabobankBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): RabobankBtn → %s", self, parent, RabobankBtn, extra={"event.action": "__init__"})
                grid.addWidget(RabobankBtn, 2, 4)
                RabobankBtn.setIcon(QIcon('./images/logos/Betaal/Rabobank.png'))
                RabobankBtn.setIconSize(QSize(90, 60))
                RabobankBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                RegioBankBtn = QPushButton()
                logger.debug("__init__(parent=%s): RegioBankBtn → %s", parent, RegioBankBtn, extra={"event.action": "__init__"})
                RegioBankBtn.clicked.connect(lambda: handler(m_email, self))
                RegioBankBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): RegioBankBtn → %s", self, parent, RegioBankBtn, extra={"event.action": "__init__"})
                grid.addWidget(RegioBankBtn, 3, 0)
                RegioBankBtn.setIcon(QIcon('./images/logos/Betaal/RegioBank.png'))
                RegioBankBtn.setIconSize(QSize(90, 60))
                RegioBankBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                SNSBankBtn = QPushButton()
                logger.debug("__init__(parent=%s): SNSBankBtn → %s", parent, SNSBankBtn, extra={"event.action": "__init__"})
                SNSBankBtn.clicked.connect(lambda: handler(m_email, self))
                SNSBankBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): SNSBankBtn → %s", self, parent, SNSBankBtn, extra={"event.action": "__init__"})
                grid.addWidget(SNSBankBtn, 3, 1)
                SNSBankBtn.setIcon(QIcon('./images/logos/Betaal/SNSBank.png'))
                SNSBankBtn.setIconSize(QSize(90, 60))
                SNSBankBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                TriodosBankBtn = QPushButton()
                logger.debug("__init__(parent=%s): TriodosBankBtn → %s", parent, TriodosBankBtn, extra={"event.action": "__init__"})
                TriodosBankBtn.clicked.connect(lambda: handler(m_email, self))
                TriodosBankBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): TriodosBankBtn → %s", self, parent, TriodosBankBtn, extra={"event.action": "__init__"})
                grid.addWidget(TriodosBankBtn, 3, 2)
                TriodosBankBtn.setIcon(QIcon('./images/logos/Betaal/TriodosBank.png'))
                TriodosBankBtn.setIconSize(QSize(90, 60))
                TriodosBankBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                VanLanschotBtn = QPushButton()
                logger.debug("__init__(parent=%s): VanLanschotBtn → %s", parent, VanLanschotBtn, extra={"event.action": "__init__"})
                VanLanschotBtn.clicked.connect(lambda: handler(m_email, self))
                VanLanschotBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): VanLanschotBtn → %s", self, parent, VanLanschotBtn, extra={"event.action": "__init__"})
                grid.addWidget(VanLanschotBtn, 3, 3)
                VanLanschotBtn.setIcon(QIcon('./images/logos/Betaal/VanLanschot.png'))
                VanLanschotBtn.setIconSize(QSize(90, 60))
                VanLanschotBtn.setStyleSheet("color: black;  background-color: gainsboro") 
                
                credit = QLabel()
                logger.debug("__init__(parent=%s): credit → %s", parent, credit, extra={"event.action": "__init__"})
                pixmap = QPixmap('./images/logos/Betaal/creditcard.jpg')
                credit.setPixmap(pixmap.scaled(120, 70))
                logger.debug("__init__(self=%s,parent=%s): credit → %s", self, parent, credit, extra={"event.action": "__init__"})
                grid.addWidget(credit, 4, 0, 1, 5, Qt.AlignCenter)
                 
                VisaBtn = QPushButton()
                logger.debug("__init__(parent=%s): VisaBtn → %s", parent, VisaBtn, extra={"event.action": "__init__"})
                VisaBtn.clicked.connect(lambda: handler(m_email, self))
                VisaBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): VisaBtn → %s", self, parent, VisaBtn, extra={"event.action": "__init__"})
                grid.addWidget(VisaBtn, 5, 1)
                VisaBtn.setIcon(QIcon('./images/logos/Betaal/Visa.png'))
                VisaBtn.setIconSize(QSize(90, 60))
                VisaBtn.setStyleSheet("color: black;  background-color: gainsboro")
                                
                MasterCardBtn = QPushButton()
                logger.debug("__init__(parent=%s): MasterCardBtn → %s", parent, MasterCardBtn, extra={"event.action": "__init__"})
                MasterCardBtn.clicked.connect(lambda: handler(m_email, self))
                MasterCardBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): MasterCardBtn → %s", self, parent, MasterCardBtn, extra={"event.action": "__init__"})
                grid.addWidget(MasterCardBtn, 5, 2)
                MasterCardBtn.setIcon(QIcon('./images/logos/Betaal/MasterCard.png'))
                MasterCardBtn.setIconSize(QSize(90, 60))
                MasterCardBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                AmericanExpressBtn = QPushButton()
                logger.debug("__init__(parent=%s): AmericanExpressBtn → %s", parent, AmericanExpressBtn, extra={"event.action": "__init__"})
                AmericanExpressBtn.clicked.connect(lambda: handler(m_email, self))
                AmericanExpressBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): AmericanExpressBtn → %s", self, parent, AmericanExpressBtn, extra={"event.action": "__init__"})
                grid.addWidget(AmericanExpressBtn, 5, 3)
                AmericanExpressBtn.setIcon(QIcon('./images/logos/Betaal/AmericanExpress.png'))
                AmericanExpressBtn.setIconSize(QSize(90, 60))
                AmericanExpressBtn.setStyleSheet("color: black;  background-color: gainsboro")
                
                PayPalBtn = QPushButton()
                logger.debug("__init__(parent=%s): PayPalBtn → %s", parent, PayPalBtn, extra={"event.action": "__init__"})
                PayPalBtn.clicked.connect(lambda: handler(m_email, self))
                PayPalBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): PayPalBtn → %s", self, parent, PayPalBtn, extra={"event.action": "__init__"})
                grid.addWidget(PayPalBtn, 6, 0)
                PayPalBtn.setIcon(QIcon('./images/logos/Betaal/PayPal.png'))
                PayPalBtn.setIconSize(QSize(90, 60))
                PayPalBtn.setStyleSheet("color: black;  background-color: gainsboro")
                                        
                afterPayBtn = QPushButton()
                logger.debug("__init__(parent=%s): afterPayBtn → %s", parent, afterPayBtn, extra={"event.action": "__init__"})
                afterPayBtn.clicked.connect(lambda: handler(m_email, self))
                afterPayBtn.setCheckable(True)
                logger.debug("__init__(self=%s,parent=%s): afterPayBtn → %s", self, parent, afterPayBtn, extra={"event.action": "__init__"})
                grid.addWidget(afterPayBtn, 6, 4)
                afterPayBtn.setIcon(QIcon('./images/logos/Betaal/afterpay.png'))
                afterPayBtn.setIconSize(QSize(90, 60))
                afterPayBtn.setStyleSheet("color: black;  background-color: gainsboro")
       
                sluitenBtn = QPushButton('Sluiten')
                logger.debug("__init__(parent=%s): sluitenBtn → %s", parent, sluitenBtn, extra={"event.action": "__init__"})
                sluitenBtn.clicked.connect(self.accept)
                
                grid.addWidget(sluitenBtn, 7, 4)
                sluitenBtn.setFont(QFont("Arial",10))
                sluitenBtn.setFixedWidth(100) 
                sluitenBtn.setStyleSheet("color: black;  background-color: gainsboro")
                logger.debug("__init__(self=%s,parent=%s): sluitenBtn → %s", self, parent, sluitenBtn, extra={"event.action": "__init__"})
                
                grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 8, 0, 1, 6, Qt.AlignCenter)
                logger.debug("<<< Exiting __init__(parent=%s)", parent, extra={"event.action": "__init__"})
                                
                def handler(m_email, self):
                    logger.warning(">>> Entering handler(m_email=<redacted>)", extra={"event.action": "handler"})
                    if PayPalBtn.isChecked() or ABNamroBtn.isChecked() or afterPayBtn.isChecked()\
                        or ASNBankBtn.isChecked() or INGBtn.isChecked() or KnabBtn.isChecked()\
                        or RabobankBtn.isChecked() or RegioBankBtn.isChecked() or\
                        SNSBankBtn.isChecked() or TriodosBankBtn.isChecked() or\
                        VanLanschotBtn.isChecked() or AmericanExpressBtn.isChecked() or\
                        MasterCardBtn.isChecked() or VisaBtn.isChecked():
                    
                        #indien produktie doorgeven bedrag en naam Pandora BV Vianen
                        #en klant e-mail bij terugontvangst akoord onderstaand uitvoeren
                        #anders melding om opnieuw betaling uit te voeren!
                        rpsel = con.execute(selbest)
                        logger.debug("handler(m_email=<redacted>): rpsel → %s", rpsel, extra={"event.action": "handler"})
                        for row in rpsel:
                            verwerkArtikel(row[1], 0, m_email, row[3], self, klmail)
                            delsel = delete(webbestellingen).where(webbestellingen.c.email == m_email)
                            logger.debug("handler(m_email=<redacted>): delsel → %s", delsel, extra={"event.action": "handler"})
                            con.execute(delsel)
                        bestGelukt()
                        self.close()
                    else:
                        betMislukt()
                        self.close()
                        logger.debug("<<< Exiting handler(m_email=<redacted>)", extra={"event.action": "handler"})
                               
        win = Widget()
        win.exec_()
    else:
        geenRegels()
 
def artKeuze(m_email, retstat, klmail):
    logger.warning(">>> Entering artKeuze(m_email=<redacted>,retstat=%s,klmail=%s)", retstat, klmail, extra={"event.action": "artKeuze", "logrite.retstat": retstat, "logrite.klmail": klmail})
    class Widget(QDialog):
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            self.setWindowTitle("Opvragen / Bestellen Webartikelen")
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    
            self.setFont(QFont('Arial', 10))
    
            self.Keuze = QLabel()
            k0Edit = QComboBox()
            k0Edit.setFixedWidth(240)
            k0Edit.setFont(QFont("Arial",10))
            k0Edit.setStyleSheet("color: black;  background-color: #F8F7EE")
            k0Edit.addItem(' Sorteersleutel voor zoeken')
            k0Edit.addItem('1. Gesorteerd op artikelnr')
            k0Edit.addItem('2. Gesorteerd op voorraad')
            k0Edit.addItem('3. Gefilterd omschrijving')
            k0Edit.addItem('4. Gefilterd artikelgroep.')
            k0Edit.addItem('5. Gefilterd opslaglocatie.')
            k0Edit.activated[str].connect(self.k0Changed)
            
            self.Zoekterm = QLabel()
            zktermEdit = QLineEdit()
            zktermEdit.setFixedWidth(240)
            zktermEdit.setFont(QFont("Arial",10))
            zktermEdit.textChanged.connect(self.zktermChanged)
     
            grid = QGridLayout()
            grid.setSpacing(20)
                          
            lbl = QLabel()
            pixmap = QPixmap('./images/logos/verbinding.jpg')
            lbl.setPixmap(pixmap)
            grid.addWidget(lbl , 1, 0, 1 ,2)
            
            logo = QLabel()
            pixmap = QPixmap('./images/logos/logo.jpg')
            logo.setPixmap(pixmap)
            grid.addWidget(logo , 1, 1, 1, 2, Qt.AlignRight)
                                  
            grid.addWidget(k0Edit, 2, 1)
            lbl1 = QLabel('Zoekterm')  
            lbl1.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl1, 3, 0)
            grid.addWidget(zktermEdit, 3, 1)
            
            self.setLayout(grid)
            self.setGeometry(500, 300, 150, 150)
            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 6, 0, 1, 3)
        
            applyBtn = QPushButton('Zoeken')
            applyBtn.clicked.connect(self.accept)
      
            grid.addWidget(applyBtn, 5, 1, 1, 1, Qt.AlignRight)
            applyBtn.setFont(QFont("Arial",10))
            applyBtn.setFixedWidth(100)
            applyBtn.setStyleSheet("color: black;  background-color: gainsboro")
            
            closeBtn = QPushButton('Sluiten')
            closeBtn.clicked.connect(lambda: windowSluit(self, m_email))
    
            grid.addWidget(closeBtn, 5, 1, 1, 1)
            closeBtn.setFont(QFont("Arial",10))
            closeBtn.setFixedWidth(100)
            closeBtn.setStyleSheet("color: black;  background-color: gainsboro")
            
        def k0Changed(self, text):
            logger.warning(">>> Entering k0Changed(text=%s)", text, extra={"event.action": "k0Changed", "logrite.text": text})
            self.Keuze.setText(text)
            logger.debug("<<< Exiting k0Changed(text=%s)", text, extra={"event.action": "k0Changed", "logrite.text": text})
            
        def zktermChanged(self, text):
            logger.warning(">>> Entering zktermChanged(text=%s)", text, extra={"event.action": "zktermChanged", "logrite.text": text})
            self.Zoekterm.setText(text)
            logger.debug("<<< Exiting zktermChanged(text=%s)", text, extra={"event.action": "zktermChanged", "logrite.text": text})
 
        def returnk0(self):
            logger.warning(">>> Entering returnk0()", extra={"event.action": "returnk0"})
            logger.debug("<<< Exiting returnk0()", extra={"event.action": "returnk0"})
            return self.Keuze.text()
        
        def returnzkterm(self):
            logger.warning(">>> Entering returnzkterm()", extra={"event.action": "returnzkterm"})
            logger.debug("<<< Exiting returnzkterm()", extra={"event.action": "returnzkterm"})
            return self.Zoekterm.text()
        
        @staticmethod
        def getData(parent=None):
            logger.warning(">>> Entering getData(parent=%s)", parent, extra={"event.action": "getData"})
            dialog = Widget(parent)
            logger.debug("getData(parent=%s): dialog → %s", parent, dialog, extra={"event.action": "getData"})
            dialog.exec_()
            logger.debug("<<< Exiting getData(parent=%s)", parent, extra={"event.action": "getData"})
            return [dialog.returnk0(), dialog.returnzkterm()] 
        
    window = Widget()
    data = window.getData()
    if not data[0] or data[0][0] == ' ':
        keuze = 0
    elif data[0]:
        keuze = int(data[0][0])
    else:
        keuze = 0
    if data[1]:
        zoekterm = data[1]
    else:
        zoekterm = ''
    toonArtikellijst(m_email, retstat, keuze, zoekterm, klmail)
                   
def toonArtikellijst(m_email, retstat, keuze, zoekterm, klmail):
    logger.warning(">>> Entering toonArtikellijst(m_email=<redacted>,retstat=%s,keuze=%s,zoekterm=%s,klmail=%s)", retstat, keuze, zoekterm, klmail, extra={"event.action": "toonArtikellijst", "logrite.retstat": retstat, "logrite.keuze": keuze, "logrite.zoekterm": zoekterm, "logrite.klmail": klmail})
    class MyWindow(QDialog):
        def __init__(self, data_list, header, *args):
            QWidget.__init__(self, *args,)
            self.setGeometry(50, 50, 1500, 900)
            self.setWindowTitle('Materiaallijst')
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
            self.setWindowFlags(self.windowFlags()| Qt.WindowSystemMenuHint |
                              Qt.WindowMinMaxButtonsHint)
            table_model = MyTableModel(self, data_list, header)
            table_view = QTableView()
            table_view.setModel(table_model)
            font = QFont("Arial", 10)
            table_view.setFont(font)
            table_view.resizeColumnsToContents()
            table_view.setSelectionBehavior(QTableView.SelectRows)
            table_view.setColumnWidth(2, 100)
            table_view.verticalHeader().setDefaultSectionSize(75)
            table_view.setItemDelegateForColumn(2, showImage(self))
            table_view.clicked.connect(showSelart)
            layout = QVBoxLayout(self)
            layout.addWidget(table_view)
            self.setLayout(layout)
    
    class MyTableModel(QAbstractTableModel):
        def __init__(self, parent, mylist, header, *args):
            QAbstractTableModel.__init__(self, parent, *args)
            self.mylist = mylist
            self.header = header
        def rowCount(self, parent):
            return len(self.mylist)
        def columnCount(self, parent):
            return len(self.mylist[0])
        def data(self, index, role):
            veld = self.mylist[index.row()][index.column()]
            if not index.isValid():
                return None
            elif role == Qt.TextAlignmentRole and (type(veld) == float or type(veld) == int):
                return Qt.AlignRight | Qt.AlignVCenter
            elif role != Qt.DisplayRole:
                return None
            if type(veld) == float:
                return '{:12.2f}'.format(veld)
            else:
                return veld
            
        def headerData(self, col, orientation, role):
            if orientation == Qt.Horizontal and role == Qt.DisplayRole:
                return self.header[col]
            return None
        
    class showImage(QStyledItemDelegate):  
       def __init__(self, parent):
           QStyledItemDelegate.__init__(self, parent)
       def paint(self, painter, option, index):        
            painter.fillRect(option.rect,QColor(255,255,255))
            image = QImage(index.data())
            pixmap = QPixmap(image)
            pixmap.scaled(256,256) 
            return(painter.drawPixmap(option.rect, pixmap))
       
    header = ['Artikelnr','Omschrijving', 'Thumb','ArtikelPrijs', 'Voorraad',\
              'Eenheid','Minimum Voorraad','Bestelgrootte', 'Locatie',\
              'Artikelgroep', 'Categorie', 'Afmeting']
    
    metadata = MetaData()              
    artikelen = Table('artikelen', metadata,
        Column('artikelID', Integer(), primary_key=True),
        Column('artikelomschrijving', String),
        Column('thumb_artikel', String),
        Column('artikelprijs', Float),
        Column('art_voorraad', Float),
        Column('art_eenheid', String(20)),
        Column('art_min_voorraad', Float),
        Column('art_bestelgrootte', Float),
        Column('locatie_magazijn', String(10)),
        Column('artikelgroep', String),
        Column('categorie', String(10)),
        Column('afmeting', String))
    
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    con = engine.connect()
    if keuze == 1:
        sel = select([artikelen]).order_by(artikelen.c.artikelID)
    elif keuze == 2:
        sel = select([artikelen]).order_by(artikelen.c.art_voorraad)
    elif keuze == 3:
        sel = select([artikelen]).where(artikelen.c.artikelomschrijving.ilike\
           ('%'+zoekterm+'%')).order_by(artikelen.c.artikelID) 
    elif keuze == 4:
        sel = select([artikelen]).where(artikelen.c.artikelgroep.ilike\
            ('%'+zoekterm+'%')).order_by(artikelen.c.artikelgroep)
    elif keuze == 5:
        sel = select([artikelen]).where(artikelen.c.locatie_magazijn.\
        ilike('%'+zoekterm+'%')).order_by(artikelen.c.locatie_magazijn)
    else:
        ongInvoer()
        artKeuze(m_email, retstat, klmail)

    if con.execute(sel).fetchone():
        rpartikelen = con.execute(sel)
    else:
        geenRecord()
        artKeuze(m_email,retstat,klmail)
     
    data_list=[]
    for row in rpartikelen:
        data_list += [(row)]
        
    def showSelart(idx):
        logger.warning(">>> Entering showSelart(idx=%s)", idx, extra={"event.action": "showSelart", "logrite.idx": idx})
        martnr = idx.data()
        logger.debug("showSelart(idx=%s): martnr → %s", idx, martnr, extra={"event.action": "showSelart", "logrite.idx": idx})
        if idx.column() == 0:
            header = ['Artikelnr','Omschrijving','ArtikelPrijs', 'Voorraad',\
              'Eenheid','Minimum Voorraad','Bestelgrootte', 'Locatie',\
              'Artikelgroep', 'Categorie', 'Afmeting', 'Afbeelding']
            logger.debug("showSelart(idx=%s): header → %s", idx, header, extra={"event.action": "showSelart", "logrite.idx": idx})
        
            metadata = MetaData()              
            logger.debug("showSelart(idx=%s): metadata → %s", idx, metadata, extra={"event.action": "showSelart", "logrite.idx": idx})
            artikelen = Table('artikelen', metadata,
                Column('artikelID', Integer(), primary_key=True),
                Column('artikelomschrijving', String),
                Column('artikelprijs', Float),
                Column('art_voorraad', Float),
                Column('art_eenheid', String(20)),
                Column('art_min_voorraad', Float),
                Column('art_bestelgrootte', Float),
                Column('locatie_magazijn', String(10)),
                Column('artikelgroep', String),
                Column('categorie', String(10)),
                Column('afmeting', String),
                Column('thumb_artikel', String),
                Column('foto_artikel', String))
            params_finance = Table('params_finance', metadata,
                Column('financeID', Integer, primary_key=True),
                Column('factor', Float),
                Column('amount', Float))
             
            engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
            logger.debug("showSelart(idx=%s): engine → %s", idx, engine, extra={"event.action": "showSelart", "logrite.idx": idx})
            con = engine.connect()
            logger.debug("showSelart(idx=%s): con → %s", idx, con, extra={"event.action": "showSelart", "logrite.idx": idx})
      
            sel = select([artikelen]).where(artikelen.c.artikelID == martnr)
            logger.debug("showSelart(idx=%s): sel → %s", idx, sel, extra={"event.action": "showSelart", "logrite.idx": idx})
            rpartikelen = con.execute(sel).first()
            logger.debug("showSelart(idx=%s): rpartikelen → %s", idx, rpartikelen, extra={"event.action": "showSelart", "logrite.idx": idx})

            selpar = select([params_finance]).order_by(params_finance.c.financeID)
            logger.debug("showSelart(idx=%s): selpar → %s", idx, selpar, extra={"event.action": "showSelart", "logrite.idx": idx})
            rppar = con.execute(selpar).fetchall()
            logger.debug("showSelart(idx=%s): rppar → %s", idx, rppar, extra={"event.action": "showSelart", "logrite.idx": idx})
            verkprijs = rpartikelen[2]*(1+rppar[3][1])*(1+rppar[0][1])
            logger.debug("showSelart(idx=%s): verkprijs → %s", idx, verkprijs, extra={"event.action": "showSelart", "logrite.idx": idx})
                                 
            class MainWindow(QDialog):
                logger.debug("<<< Exiting showSelart(idx=%s)", idx, extra={"event.action": "showSelart", "logrite.idx": idx})
                def __init__(self):
                    QDialog.__init__(self)
                    
                    grid = QGridLayout()
                    grid.setSpacing(20)
                                
                    self.setWindowTitle("Bestellingen Webartikelen")
                    self.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
                    
                    self.setFont(QFont('Arial', 10))   
                                                      
                    self.lbl = QLabel()
                    logger.debug("__init__(): self.lbl → %s", self.lbl, extra={"event.action": "__init__"})
                    self.pixmap = QPixmap('./images/logos/verbinding.jpg')
                    self.lbl.setPixmap(self.pixmap)
                    grid.addWidget(self.lbl , 0, 0)
                    
                    grid.addWidget(QLabel('Bestellingen Webartikelen'),0, 1, 1, 2)
            
                    self.logo = QLabel()
                    logger.debug("__init__(): self.logo → %s", self.logo, extra={"event.action": "__init__"})
                    self.pixmap = QPixmap('./images/logos/logo.jpg')
                    self.logo.setPixmap(self.pixmap)
                    grid.addWidget(self.logo , 0, 2, 1, 1, Qt.AlignRight)                
                    index = 1
                    for item in header:
                        self.lbl = QLabel(header[index-1])
                        self.Gegevens = QLabel()
                        logger.debug("__init__(): self.Gegevens → %s", self.Gegevens, extra={"event.action": "__init__"})
                        if index == 2:
                            q1Edit = QLineEdit(str(rpartikelen[index-1]))
                            logger.debug("__init__(): q1Edit → %s", q1Edit, extra={"event.action": "__init__"})
                            q1Edit.setFixedWidth(400)
                        elif index == 3:
                            q1Edit = QLineEdit('{:12.2f}'.format(rpartikelen[index-1]*(1+rppar[3][1])*(1+rppar[0][1])))
                            logger.debug("__init__(self=%s): q1Edit → %s", self, q1Edit, extra={"event.action": "__init__"})
                            q1Edit.setFixedWidth(100)
                            q1Edit.setAlignment(Qt.AlignRight)
                        elif index == 12:
                            pixmap = QPixmap(rpartikelen[11])
                            lbl21 = QLabel(self)
                            logger.debug("__init__(): lbl21 → %s", lbl21, extra={"event.action": "__init__"})
                            logger.debug("__init__(self=%s): lbl21 → %s", self, lbl21, extra={"event.action": "__init__"})
                            lbl21.setPixmap(pixmap)
                            grid.addWidget(lbl21 , index, 1, 3, 1)
                        else:
                            if type(rpartikelen[index-1]) == str:
                                q1Edit = QLineEdit(str(rpartikelen[index-1]))
                                q1Edit.setFixedWidth(100)
                            else:
                                q1Edit = QLineEdit('{:12.2f}'.format(rpartikelen[index-1]))
                                q1Edit.setFixedWidth(100)
                                q1Edit.setAlignment(Qt.AlignRight)
                                                   
                        q1Edit.setStyleSheet("QLineEdit { font-size: 10pt; font-family: Arial; color: black }")
                        q1Edit.setDisabled(True)
                        grid.addWidget(self.lbl, index, 0)
                        if index != 12 and index != 13:
                            grid.addWidget(q1Edit, index, 1, 1, 2)
          
                        index +=1
                    
                    self.Bestelaantal = QLabel(self)
                    logger.debug("__init__(): self.Bestelaantal → %s", self.Bestelaantal, extra={"event.action": "__init__"})
                    if retstat == 0:
                        self.Bestelaantal.setText('                     Bestelaantal ')
                    else:
                        self.Bestelaantal.setText('                          Retouraantal')
                    self.best = QLineEdit(self)
                    logger.debug("__init__(): self.best → %s", self.best, extra={"event.action": "__init__"})
                    self.best.setFixedWidth(50)
                    
                    reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    logger.debug("__init__(): reg_ex → %s", reg_ex, extra={"event.action": "__init__"})
                    input_validator = QRegExpValidator(reg_ex, self.best)
                    logger.debug("__init__(): input_validator → %s", input_validator, extra={"event.action": "__init__"})
                    self.best.setValidator(input_validator)
                    
                    grid.addWidget(self.Bestelaantal, index-1, 1)
                    grid.addWidget(self.best, index-1, 1, 1, 1, Qt.AlignRight)
                    
                    subtot = 0
                    btwsub = 0
                    basket = QPushButton()
                    logger.debug("__init__(): basket → %s", basket, extra={"event.action": "__init__"})
                    grid.addWidget(basket, index-5, 2, 2, 1, Qt.AlignLeft)
                    btnStatus = False
                    basket.setIcon(QIcon('./images/logos/basket.jpg'))
                    basket.setIconSize(QSize(90, 90))
                    basket.setStyleSheet("color: black;  background-color: gainsboro")
                    logger.debug("__init__(self=%s): basket → %s", self, basket, extra={"event.action": "__init__"})
                    basket.clicked.connect(lambda: showBasket(m_email, self, btnStatus, klmail, subtot,btwsub))
                                      
                    fotoBtn = QPushButton('Foto groot')
                    logger.debug("__init__(): fotoBtn → %s", fotoBtn, extra={"event.action": "__init__"})
                    fotoBtn.clicked.connect(lambda: showFoto(rpartikelen[12]))
            
                    grid.addWidget(fotoBtn, index-3, 2, 1, 1, Qt.AlignTop)
                    fotoBtn.setFont(QFont("Arial",10))
                    fotoBtn.setFixedWidth(100) 
                    fotoBtn.setStyleSheet("color: black;  background-color: gainsboro")
                    logger.debug("__init__(self=%s): fotoBtn → %s", self, fotoBtn, extra={"event.action": "__init__"})
                        
                    terugBtn = QPushButton('Sluiten')
                    logger.debug("__init__(): terugBtn → %s", terugBtn, extra={"event.action": "__init__"})
                    terugBtn.clicked.connect(self.accept)
            
                    grid.addWidget(terugBtn, index-2, 2)
                    terugBtn.setFont(QFont("Arial",10))
                    terugBtn.setFixedWidth(100) 
                    terugBtn.setStyleSheet("color: black;  background-color: gainsboro")
                    logger.debug("__init__(self=%s): terugBtn → %s", self, terugBtn, extra={"event.action": "__init__"})
                    
                    mhoev = self.best
                    if retstat == 1:
                        basket.setDisabled(True)
                        bestelBtn = QPushButton('Retour')
                        logger.debug("__init__(): bestelBtn → %s", bestelBtn, extra={"event.action": "__init__"})
                        bestelBtn.clicked.connect(lambda: verwerkArtikel(martnr,retstat, m_email, mhoev, self, klmail))
                    else:
                        basket.setDisabled(False)
                        bestelBtn = QPushButton('Bestellen')
                        bestelBtn.clicked.connect(lambda: vulBasket(martnr, m_email, mhoev, verkprijs, self))
                     
                    grid.addWidget(bestelBtn, index-1, 2)
                    bestelBtn.setFont(QFont("Arial",10))
                    bestelBtn.setFixedWidth(100) 
                    bestelBtn.setStyleSheet("color: black;  background-color: gainsboro")
                    logger.debug("__init__(self=%s): bestelBtn → %s", self, bestelBtn, extra={"event.action": "__init__"})
                 
                    grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), index+4, 0, 1, 3, Qt.AlignCenter)
                                                                               
                    self.setLayout(grid)
                    self.setGeometry(300, 150, 150, 150)
                                                               
            mainWin = MainWindow()
            mainWin.exec_()
                      
    win = MyWindow(data_list, header)
    win.exec_()
    artKeuze(m_email, retstat, klmail)