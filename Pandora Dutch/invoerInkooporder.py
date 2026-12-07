from login import hoofdMenu
import datetime
from PyQt5.QtWidgets import QLabel, QLineEdit, QGridLayout, QPushButton,\
            QDialog, QMessageBox #,QDateEdit
from PyQt5.QtGui import QRegExpValidator, QFont, QPixmap, QIcon
from PyQt5.QtCore import Qt, QRegExp
from sqlalchemy import (Table, Column, Integer, String, Float, Boolean, ForeignKey, \
                        MetaData, create_engine, select, insert, update, and_, func)
import logging
logger = logging.getLogger(__name__)
    
def foutInvoer():
    logger.warning(">>> Entering foutInvoer()", extra={"event.action": "foutInvoer"})
    msg = QMessageBox()
    msg.setFont(QFont("Arial", 10))
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Verplichte Invoer!')
    msg.setWindowTitle('Invoer werkorders')
    logger.debug("foutInvoer(): msg → %s", msg, extra={"event.action": "foutInvoer"})
    msg.exec_()
    logger.debug("<<< Exiting foutInvoer()", extra={"event.action": "foutInvoer"})
    
def foutLeverancier():
    logger.warning(">>> Entering foutLeverancier()", extra={"event.action": "foutLeverancier"})
    msg = QMessageBox()
    msg.setFont(QFont("Arial", 10))
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))        
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Leverancier niet gevonden!')
    msg.setWindowTitle('INKOOPORDER')
    logger.debug("foutLeverancier(): msg → %s", msg, extra={"event.action": "foutLeverancier"})
    msg.exec_()
    logger.debug("<<< Exiting foutLeverancier()", extra={"event.action": "foutLeverancier"})

def geenArtnr():
    logger.warning(">>> Entering geenArtnr()", extra={"event.action": "geenArtnr"})
    msg = QMessageBox()
    msg.setFont(QFont("Arial", 10))
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Geen bestaand artikel gevonden\nNieuw artikelnummer wordt aangemaakt!')
    msg.setWindowTitle('Invoer Artikelnummer')               
    logger.debug("geenArtnr(): msg → %s", msg, extra={"event.action": "geenArtnr"})
    msg.exec_() 
    logger.debug("<<< Exiting geenArtnr()", extra={"event.action": "geenArtnr"})

def invoerOk(mregel):
    logger.warning(">>> Entering invoerOk(mregel=%s)", mregel, extra={"event.action": "invoerOk", "logrite.mregel": mregel})
    msg = QMessageBox()
    msg.setFont(QFont("Arial", 10))
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Information)
    msg.setText('Bestelregel '+str(mregel)+' ingevoerd')
    msg.setWindowTitle('Bestelling regelinkooporder')
    logger.debug("invoerOk(mregel=%s): msg → %s", mregel, msg, extra={"event.action": "invoerOk", "logrite.mregel": mregel})
    msg.exec_()
    logger.debug("<<< Exiting invoerOk(mregel=%s)", mregel, extra={"event.action": "invoerOk", "logrite.mregel": mregel})
    
def reedsBesteld():
    logger.warning(">>> Entering reedsBesteld()", extra={"event.action": "reedsBesteld"})
    msg = QMessageBox()
    msg.setFont(QFont("Arial", 10))
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Information)
    msg.setText('Dit produkt is in de bestelprocedure\nBestellen is weer mogelijk na uitlevering!')
    msg.setWindowTitle('Bestelling regelinkooporder')
    logger.debug("reedsBesteld(): msg → %s", msg, extra={"event.action": "reedsBesteld"})
    msg.exec_()
    logger.debug("<<< Exiting reedsBesteld()", extra={"event.action": "reedsBesteld"})
    
def foutArtikel():
    logger.warning(">>> Entering foutArtikel()", extra={"event.action": "foutArtikel"})
    msg = QMessageBox()
    msg.setFont(QFont("Arial", 10))
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Onjuist artikelnummer, of niet alle vereiste gegevens ingevoerd!')
    msg.setWindowTitle('Bestelling regel inkooporder')
    logger.debug("foutArtikel(): msg → %s", msg, extra={"event.action": "foutArtikel"})
    msg.exec_()
    logger.debug("<<< Exiting foutArtikel()", extra={"event.action": "foutArtikel"})
        
def onvBesteld(aantal):
    logger.warning(">>> Entering onvBesteld(aantal=%s)", aantal, extra={"event.action": "onvBesteld", "logrite.aantal": aantal})
    msg = QMessageBox()
    msg.setFont(QFont("Arial", 10))
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Critical)
    msg.setText('Er zijn '+str(aantal)+' artikelen minder opgegeven'+
     '\nom in reserveringen minus voorraad te voorzien!'+\
     '\nZie "Voorraadmanagement-Reserveringen"'+\
     '\nVoer de bestelregel opnieuw in met vergrote hoeveelheid!')
    logger.debug("onvBesteld(aantal=%s): msg → %s", aantal, msg, extra={"event.action": "onvBesteld", "logrite.aantal": aantal})
    msg.setWindowTitle('Bestelling regel inkooporder')
    msg.exec_()
    logger.debug("<<< Exiting onvBesteld(aantal=%s)", aantal, extra={"event.action": "onvBesteld", "logrite.aantal": aantal})
  
def windowSluit(self, m_email):
    logger.warning(">>> Entering windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    self.close()
    hoofdMenu(m_email)
    logger.debug("<<< Exiting windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    
def sluitRegels(m_email, mlevnr, mregel, self):
    logger.warning(">>> Entering sluitRegels(m_email=<redacted>,mlevnr=%s,mregel=%s)", mlevnr, mregel, extra={"event.action": "sluitRegels", "logrite.mlevnr": mlevnr, "logrite.mregel": mregel})
    self.close()
    zoekLeverancier(m_email, mlevnr, mregel)
    logger.debug("<<< Exiting sluitRegels(m_email=<redacted>,mlevnr=%s,mregel=%s)", mlevnr, mregel, extra={"event.action": "sluitRegels", "logrite.mlevnr": mlevnr, "logrite.mregel": mregel})

def foutLeveranciernr():
    logger.warning(">>> Entering foutLeveranciernr()", extra={"event.action": "foutLeveranciernr"})
    class Widget(QDialog):
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            msg = QMessageBox()
            msg.setStyleSheet("color: black;  background-color: gainsboro")
            msg.setIcon(QMessageBox.Warning)
            msg.setText('Leverancier niet gevonden!')
            msg.setWindowTitle('Bestelling inkooporder')
            msg.exec_()
            
    window = Widget()
    window.show() 
                
def _11check(mlevnr):
    logger.warning(">>> Entering _11check(mlevnr=%s)", mlevnr, extra={"event.action": "_11check", "logrite.mlevnr": mlevnr})
    number = str(mlevnr)
    logger.debug("_11check(mlevnr=%s): number → %s", mlevnr, number, extra={"event.action": "_11check", "logrite.mlevnr": mlevnr})
    total = 0       
    logger.debug("_11check(mlevnr=%s): total → %s", mlevnr, total, extra={"event.action": "_11check", "logrite.mlevnr": mlevnr})
    fullnumber = number                       
    for i in range(8):
        total += int(fullnumber[i])*(9-i)
        checkdigit = total % 11
    if checkdigit == 10:
        checkdigit = 0
    if checkdigit == int(fullnumber[8]):
        return True
    else:
        logger.debug("<<< Exiting _11check(mlevnr=%s)", mlevnr, extra={"event.action": "_11check", "logrite.mlevnr": mlevnr})
        return False
 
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

def zoekLeverancier(m_email, mlevnr, mregel):
    logger.warning(">>> Entering zoekLeverancier(m_email=<redacted>,mlevnr=%s,mregel=%s)", mlevnr, mregel, extra={"event.action": "zoekLeverancier", "logrite.mlevnr": mlevnr, "logrite.mregel": mregel})
    metadata = MetaData()
    logger.debug("zoekLeverancier(m_email=<redacted>,mlevnr=%s,mregel=%s): metadata → %s", mlevnr, mregel, metadata, extra={"event.action": "zoekLeverancier", "logrite.mlevnr": mlevnr, "logrite.mregel": mregel})
    leveranciers = Table('leveranciers', metadata,
        Column('leverancierID', Integer(), primary_key=True),
        Column('bedrijfsnaam', String),
        Column('rechtsvorm', String),
        Column('postcode', String),
        Column('huisnummer', String),
        Column('toevoeging', String))
            
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("zoekLeverancier(m_email=<redacted>,mlevnr=%s,mregel=%s): engine → %s", mlevnr, mregel, engine, extra={"event.action": "zoekLeverancier", "logrite.mlevnr": mlevnr, "logrite.mregel": mregel})
    conn = engine.connect()
    logger.debug("zoekLeverancier(m_email=<redacted>,mlevnr=%s,mregel=%s): conn → %s", mlevnr, mregel, conn, extra={"event.action": "zoekLeverancier", "logrite.mlevnr": mlevnr, "logrite.mregel": mregel})

    class Widget(QDialog):
        logger.debug("<<< Exiting zoekLeverancier(m_email=<redacted>,mlevnr=%s,mregel=%s)", mlevnr, mregel, extra={"event.action": "zoekLeverancier", "logrite.mlevnr": mlevnr, "logrite.mregel": mregel})
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            self.setWindowTitle("Leverancier zoeken materialen.")
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    
            self.setFont(QFont('Arial', 10))
                            
            self.Leveranciernummer = QLabel()
            levEdit = QLineEdit(str(mlevnr))
            levEdit.setFixedWidth(100)
            levEdit.setFont(QFont("Arial",10))
            levEdit.textChanged.connect(self.levChanged)
            reg_ex = QRegExp('^[3]{1}[0-9]{8}$')
            input_validator = QRegExpValidator(reg_ex, levEdit)
            levEdit.setValidator(input_validator)
                            
            grid = QGridLayout()
            grid.setSpacing(20)
    
            lbl = QLabel()
            pixmap = QPixmap('./images/logos/verbinding.jpg')
            lbl.setPixmap(pixmap)
            grid.addWidget(lbl , 0, 0, 1 ,2)
            
            logo = QLabel()
            pixmap = QPixmap('./images/logos/logo.jpg')
            logo.setPixmap(pixmap)
            grid.addWidget(logo , 0, 2, 1, 1, Qt.AlignRight)
    
            self.setFont(QFont('Arial', 10))
     
            grid.addWidget(QLabel('Leverancier'), 2, 1)
            grid.addWidget(levEdit, 2, 2)
       
            cancelBtn = QPushButton('Sluiten')
            cancelBtn.clicked.connect(lambda: windowSluit(self, m_email))
         
            applyBtn = QPushButton('Zoeken')
            applyBtn.clicked.connect(self.accept)
                    
            grid.addWidget(applyBtn, 3, 2, 1, 1, Qt.AlignRight)
            applyBtn.setFont(QFont("Arial",10))
            applyBtn.setFixedWidth(100)
            applyBtn.setStyleSheet("color: black;  background-color: gainsboro")
        
            grid.addWidget(cancelBtn, 3, 1, 1, 1, Qt.AlignRight)
            cancelBtn.setFont(QFont("Arial",10))
            cancelBtn.setFixedWidth(100)
            cancelBtn.setStyleSheet("color: black;  background-color: gainsboro")
            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 4, 0, 1, 3, Qt.AlignCenter)
            
            self.setLayout(grid)
            self.setGeometry(600, 300, 150, 150)
    
        def levChanged(self, text):
            logger.warning(">>> Entering levChanged(text=%s)", text, extra={"event.action": "levChanged", "logrite.text": text})
            self.Leveranciernummer.setText(text)
            logger.debug("<<< Exiting levChanged(text=%s)", text, extra={"event.action": "levChanged", "logrite.text": text})
    
        def returnLeveranciernummer(self):
            logger.warning(">>> Entering returnLeveranciernummer()", extra={"event.action": "returnLeveranciernummer"})
            logger.debug("<<< Exiting returnLeveranciernummer()", extra={"event.action": "returnLeveranciernummer"})
            return self.Leveranciernummer.text()
    
        @staticmethod
        def getData(parent=None):
            dialog = Widget(parent)
            dialog.exec_()
            return [dialog.returnLeveranciernummer()]
       
    window = Widget()
    data = window.getData()
    if data[0] and len(data[0]) == 9 and _11check(data[0]):
        mlevnr = int(data[0])
    sel = select([leveranciers]).where(leveranciers.c.leverancierID == mlevnr)
    rplev = conn.execute(sel).first()
    mregel = 1
    if rplev:
        inkoopRegels(m_email, rplev, mregel)
    else:
        foutLeverancier()
        zoekLeverancier(m_email, mlevnr, mregel)
           
def bepaalInkoopOrdernr(mregel):
    logger.warning(">>> Entering bepaalInkoopOrdernr(mregel=%s)", mregel, extra={"event.action": "bepaalInkoopOrdernr", "logrite.mregel": mregel})
    metadata = MetaData()
    logger.debug("bepaalInkoopOrdernr(mregel=%s): metadata → %s", mregel, metadata, extra={"event.action": "bepaalInkoopOrdernr", "logrite.mregel": mregel})
    orders_inkoop = Table('orders_inkoop', metadata,
        Column('orderinkoopID', Integer, primary_key=True),
        Column('leverancierID', None, ForeignKey('leveranciers.c.leverancierID')))
    
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("bepaalInkoopOrdernr(mregel=%s): engine → %s", mregel, engine, extra={"event.action": "bepaalInkoopOrdernr", "logrite.mregel": mregel})
    conn = engine.connect()
    logger.debug("bepaalInkoopOrdernr(mregel=%s): conn → %s", mregel, conn, extra={"event.action": "bepaalInkoopOrdernr", "logrite.mregel": mregel})
    
    try:
        morderinkoopnr=(conn.execute(select([func.max(orders_inkoop.c.orderinkoopID,\
            type_=Integer)])).scalar())
        if mregel == 1:
            morderinkoopnr=int(maak11proef(morderinkoopnr))
        conn.close
    except:
        logger.error("Exception in bepaalInkoopOrdernr(mregel=%s)", mregel, exc_info=True, extra={"event.action": "bepaalInkoopOrdernr", "event.category": "process", "logrite.mregel": mregel})
        if mregel == 1:
            morderinkoopnr = 400000003
    logger.debug("<<< Exiting bepaalInkoopOrdernr(mregel=%s)", mregel, extra={"event.action": "bepaalInkoopOrdernr", "logrite.mregel": mregel})
    return(morderinkoopnr)
   
def Inkooporder(m_email, rplev, mregel):
    logger.warning(">>> Entering Inkooporder(m_email=<redacted>,rplev=%s,mregel=%s)", rplev, mregel, extra={"event.action": "Inkooporder", "logrite.rplev": rplev, "logrite.mregel": mregel})
    mlevnr = int(rplev[0])
    logger.debug("Inkooporder(m_email=<redacted>,rplev=%s,mregel=%s): mlevnr → %s", rplev, mregel, mlevnr, extra={"event.action": "Inkooporder", "logrite.rplev": rplev, "logrite.mregel": mregel})
    mbedrnaam = rplev[1]
    mrechtsvorm = rplev[2]
    mpostcode = rplev[3]
    mhuisnr = int(rplev[4])
    logger.debug("Inkooporder(m_email=<redacted>,rplev=%s,mregel=%s): mhuisnr → %s", rplev, mregel, mhuisnr, extra={"event.action": "Inkooporder", "logrite.rplev": rplev, "logrite.mregel": mregel})
    if rplev[5]:
        mtoev = rplev[5]
    else:
        mtoev=''
        logger.debug("Inkooporder(m_email=<redacted>,rplev=%s,mregel=%s): mtoev → %s", rplev, mregel, mtoev, extra={"event.action": "Inkooporder", "logrite.rplev": rplev, "logrite.mregel": mregel})
    import postcode
    mstrplts = postcode.checkpostcode(mpostcode, mhuisnr)
    logger.debug("Inkooporder(m_email=<redacted>,rplev=%s,mregel=%s): mstrplts → %s", rplev, mregel, mstrplts, extra={"event.action": "Inkooporder", "logrite.rplev": rplev, "logrite.mregel": mregel})
    mstraat = mstrplts[0]
    mplaats = mstrplts[1]
    logger.debug("<<< Exiting Inkooporder(m_email=<redacted>,rplev=%s,mregel=%s)", rplev, mregel, extra={"event.action": "Inkooporder", "logrite.rplev": rplev, "logrite.mregel": mregel})
    minkordnr = bepaalInkoopOrdernr(mregel)
    logger.debug("Inkooporder(m_email=<redacted>,rplev=%s,mregel=%s): minkordnr → %s", rplev, mregel, minkordnr, extra={"event.action": "Inkooporder", "logrite.rplev": rplev, "logrite.mregel": mregel})
    return(minkordnr, mlevnr, mbedrnaam, mrechtsvorm, mstraat, mhuisnr,\
               mtoev, mpostcode, mplaats)
    
def inkoopRegels(m_email, rplev, mregel):
    logger.warning(">>> Entering inkoopRegels(m_email=<redacted>,rplev=%s,mregel=%s)", rplev, mregel, extra={"event.action": "inkoopRegels", "logrite.rplev": rplev, "logrite.mregel": mregel})
    minkgeg = Inkooporder(m_email, rplev, mregel)
    logger.debug("inkoopRegels(m_email=<redacted>,rplev=%s,mregel=%s): minkgeg → %s", rplev, mregel, minkgeg, extra={"event.action": "inkoopRegels", "logrite.rplev": rplev, "logrite.mregel": mregel})
    minkordnr = minkgeg[0]
    mlevnr = minkgeg[1]
    logger.debug("<<< Exiting inkoopRegels(m_email=<redacted>,rplev=%s,mregel=%s)", rplev, mregel, extra={"event.action": "inkoopRegels", "logrite.rplev": rplev, "logrite.mregel": mregel})
    class Widget(QDialog):
        logger.error("Exception in inkoopRegels(m_email=<redacted>,rplev=%s,mregel=%s)", rplev, mregel, exc_info=True, extra={"event.action": "inkoopRegels", "event.category": "process", "logrite.rplev": rplev, "logrite.mregel": mregel})
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            logger.warning(">>> Entering __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            self.setWindowTitle('Bestelregels inkooporder materialen invoeren')
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    
            self.setFont(QFont('Arial', 10))
                       
            self.Inkoopordernummer = QLabel()
            logger.debug("__init__(parent=%s): self.Inkoopordernummer → %s", parent, self.Inkoopordernummer, extra={"event.action": "__init__"})
            inkorderEdit = QLineEdit(str(minkordnr))
            logger.debug("__init__(parent=%s): inkorderEdit → %s", parent, inkorderEdit, extra={"event.action": "__init__"})
            inkorderEdit.setStyleSheet("color: black ")
            inkorderEdit.setDisabled(True)
            inkorderEdit.setAlignment(Qt.AlignRight)
            inkorderEdit.setFixedWidth(130)
            inkorderEdit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): inkorderEdit → %s", self, parent, inkorderEdit, extra={"event.action": "__init__"})
            inkorderEdit.textChanged.connect(self.inkorderChanged) 
            
            self.BestelregelArtikel = QLabel()
            logger.debug("__init__(parent=%s): self.BestelregelArtikel → %s", parent, self.BestelregelArtikel, extra={"event.action": "__init__"})
            artEdit = QLineEdit()
            logger.debug("__init__(parent=%s): artEdit → %s", parent, artEdit, extra={"event.action": "__init__"})
            artEdit.setFixedWidth(130)
            artEdit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): artEdit → %s", self, parent, artEdit, extra={"event.action": "__init__"})
            artEdit.textChanged.connect(self.artChanged) 
            reg_ex = QRegExp("^[2]{1}[0-9]{8}$")
            logger.debug("__init__(parent=%s): reg_ex → %s", parent, reg_ex, extra={"event.action": "__init__"})
            input_validator = QRegExpValidator(reg_ex, artEdit)
            logger.debug("__init__(parent=%s): input_validator → %s", parent, input_validator, extra={"event.action": "__init__"})
            artEdit.setValidator(input_validator)
            
            self.BestelHoeveelheid = QLabel()
            logger.debug("__init__(parent=%s): self.BestelHoeveelheid → %s", parent, self.BestelHoeveelheid, extra={"event.action": "__init__"})
            hoevEdit = QLineEdit()
            logger.debug("__init__(parent=%s): hoevEdit → %s", parent, hoevEdit, extra={"event.action": "__init__"})
            hoevEdit.setFixedWidth(130)
            hoevEdit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): hoevEdit → %s", self, parent, hoevEdit, extra={"event.action": "__init__"})
            hoevEdit.textChanged.connect(self.hoevChanged) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, hoevEdit)
            hoevEdit.setValidator(input_validator)
            
            self.Inkoopeenheidsprijs = QLabel()
            logger.debug("__init__(parent=%s): self.Inkoopeenheidsprijs → %s", parent, self.Inkoopeenheidsprijs, extra={"event.action": "__init__"})
            prijsEdit = QLineEdit()
            logger.debug("__init__(parent=%s): prijsEdit → %s", parent, prijsEdit, extra={"event.action": "__init__"})
            prijsEdit.setFixedWidth(130)
            prijsEdit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): prijsEdit → %s", self, parent, prijsEdit, extra={"event.action": "__init__"})
            prijsEdit.textChanged.connect(self.prijsChanged) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, prijsEdit)
            prijsEdit.setValidator(input_validator)    
        
            self.Levering_start = QLabel()
            logger.debug("__init__(parent=%s): self.Levering_start → %s", parent, self.Levering_start, extra={"event.action": "__init__"})
            #levertEdit = QDateEdit(datetime.date)
            startEdit = QLineEdit('')
            logger.debug("__init__(parent=%s): startEdit → %s", parent, startEdit, extra={"event.action": "__init__"})
            startEdit.setCursorPosition(0)
            startEdit.setFixedWidth(130)
            startEdit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): startEdit → %s", self, parent, startEdit, extra={"event.action": "__init__"})
            startEdit.textChanged.connect(self.startChanged) 
            reg_ex = QRegExp('^[2]{1}[0]{1}[0-9]{2}[-]{1}[0-1]{1}[0-9]{1}[-]{1}[0-3]{1}[0-9]{1}$')
            input_validator = QRegExpValidator(reg_ex, startEdit)
            startEdit.setValidator(input_validator) 
            
            self.Levering_end = QLabel()
            logger.debug("__init__(parent=%s): self.Levering_end → %s", parent, self.Levering_end, extra={"event.action": "__init__"})
            #levertEdit = QDateEdit(datetime.date)
            endEdit = QLineEdit('')
            logger.debug("__init__(parent=%s): endEdit → %s", parent, endEdit, extra={"event.action": "__init__"})
            endEdit.setCursorPosition(0)
            endEdit.setFixedWidth(130)
            endEdit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): endEdit → %s", self, parent, endEdit, extra={"event.action": "__init__"})
            endEdit.textChanged.connect(self.endChanged) 
            reg_ex = QRegExp('^[2]{1}[0]{1}[0-9]{2}[-]{1}[0-1]{1}[0-9]{1}[-]{1}[0-3]{1}[0-9]{1}$')
            input_validator = QRegExpValidator(reg_ex, endEdit)
            endEdit.setValidator(input_validator)  
                        
            grid = QGridLayout()
            logger.debug("__init__(parent=%s): grid → %s", parent, grid, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): grid → %s", self, parent, grid, extra={"event.action": "__init__"})
            grid.setSpacing(20)
                          
            lbl = QLabel()
            logger.debug("__init__(parent=%s): lbl → %s", parent, lbl, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl → %s", self, parent, lbl, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/verbinding.jpg')
            logger.debug("__init__(parent=%s): pixmap → %s", parent, pixmap, extra={"event.action": "__init__"})
            lbl.setPixmap(pixmap)
            grid.addWidget(lbl ,0, 0)
            grid.addWidget(QLabel("Artikelen bestellen"), 0, 1)
            
            logo = QLabel()
            logger.debug("__init__(parent=%s): logo → %s", parent, logo, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/logo.jpg')
            logo.setPixmap(pixmap)
            logger.debug("__init__(self=%s,parent=%s): logo → %s", self, parent, logo, extra={"event.action": "__init__"})
            grid.addWidget(logo , 0, 2, 1, 1, Qt.AlignRight)
            
            self.setFont(QFont('Arial', 10))
            grid.addWidget(QLabel('Bestelling voor\nLeverancier: '+str(minkgeg[1])+\
              ',\n'+minkgeg[2]+' '+minkgeg[3]+',\n'+minkgeg[4]+' '+str(minkgeg[5])+\
              minkgeg[6]+',\n'+minkgeg[7]+' '+minkgeg[8]+'.\nOrderregel '+str(mregel)), 1, 1, 5, 2)
            
            grid.addWidget(QLabel("* Invoer vereist"), 6 , 2)
                                             
            lbl1 = QLabel('Ordernummer')  
            logger.debug("__init__(parent=%s): lbl1 → %s", parent, lbl1, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl1 → %s", self, parent, lbl1, extra={"event.action": "__init__"})
            lbl1.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl1, 6, 0)
            grid.addWidget(inkorderEdit, 6, 1)
                                          
            lbl2 = QLabel('Artikelnummer')  
            logger.debug("__init__(parent=%s): lbl2 → %s", parent, lbl2, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl2 → %s", self, parent, lbl2, extra={"event.action": "__init__"})
            lbl2.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl2, 7, 0)
            grid.addWidget(artEdit, 7, 1)
            grid.addWidget(QLabel("*"), 7,2)
            
            lbl3 = QLabel('Bestelhoeveelheid')  
            logger.debug("__init__(parent=%s): lbl3 → %s", parent, lbl3, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl3 → %s", self, parent, lbl3, extra={"event.action": "__init__"})
            lbl3.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl3, 8, 0)
            grid.addWidget(hoevEdit,8, 1)
            grid.addWidget(QLabel("*"), 8,2)
                       
            lbl4 = QLabel('Inkoopeenheidsprijs')  
            logger.debug("__init__(parent=%s): lbl4 → %s", parent, lbl4, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl4 → %s", self, parent, lbl4, extra={"event.action": "__init__"})
            lbl4.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl4, 9, 0)
            grid.addWidget(prijsEdit,9, 1)
            grid.addWidget(QLabel("*"), 9,2)
            
            lbl5 = QLabel('Levering start jjjj-mm-dd')  
            logger.debug("__init__(parent=%s): lbl5 → %s", parent, lbl5, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl5 → %s", self, parent, lbl5, extra={"event.action": "__init__"})
            lbl5.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl5, 10, 0)
            grid.addWidget(startEdit, 10, 1)
            grid.addWidget(QLabel("*"),10, 2)
            
            lbl6 = QLabel('Levering eind jjjj-mm-dd')  
            logger.debug("__init__(parent=%s): lbl6 → %s", parent, lbl6, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl6 → %s", self, parent, lbl6, extra={"event.action": "__init__"})
            lbl6.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl6, 11, 0)
            grid.addWidget(endEdit, 11, 1)
                        
            self.setLayout(grid)
            self.setGeometry(600, 300, 150, 150)
    
            applyBtn = QPushButton('Invoeren')
            logger.debug("__init__(parent=%s): applyBtn → %s", parent, applyBtn, extra={"event.action": "__init__"})
            applyBtn.clicked.connect(self.accept)
    
            grid.addWidget(applyBtn, 12, 2, 1 , 1, Qt.AlignRight)
            applyBtn.setFont(QFont("Arial",10))
            applyBtn.setFixedWidth(100)
            applyBtn.setStyleSheet("color: black;  background-color: gainsboro")
            logger.debug("__init__(self=%s,parent=%s): applyBtn → %s", self, parent, applyBtn, extra={"event.action": "__init__"})
            
            sluitBtn = QPushButton('Sluiten')
            logger.debug("__init__(parent=%s): sluitBtn → %s", parent, sluitBtn, extra={"event.action": "__init__"})
            sluitBtn.clicked.connect(lambda: sluitRegels(m_email, mlevnr, 0, self))
    
            grid.addWidget(sluitBtn, 12, 1, 1, 1, Qt.AlignRight)
            sluitBtn.setFont(QFont("Arial",10))
            sluitBtn.setFixedWidth(100)
            sluitBtn.setStyleSheet("color: black;  background-color: gainsboro")
            logger.debug("__init__(self=%s,parent=%s): sluitBtn → %s", self, parent, sluitBtn, extra={"event.action": "__init__"})
            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 13, 0, 1, 3, Qt.AlignCenter)
            logger.debug("<<< Exiting __init__(parent=%s)", parent, extra={"event.action": "__init__"})
                                                                                            
        def inkorderChanged(self, text):
            logger.warning(">>> Entering inkorderChanged(text=%s)", text, extra={"event.action": "inkorderChanged", "logrite.text": text})
            self.Inkoopordernummer.setText(text)
            logger.debug("<<< Exiting inkorderChanged(text=%s)", text, extra={"event.action": "inkorderChanged", "logrite.text": text})
            
        def artChanged(self,text):
            logger.warning(">>> Entering artChanged(text=%s)", text, extra={"event.action": "artChanged", "logrite.text": text})
            self.BestelregelArtikel.setText(text)
            logger.debug("<<< Exiting artChanged(text=%s)", text, extra={"event.action": "artChanged", "logrite.text": text})
            
        def hoevChanged(self,text):
            logger.warning(">>> Entering hoevChanged(text=%s)", text, extra={"event.action": "hoevChanged", "logrite.text": text})
            self.BestelHoeveelheid.setText(text)
            logger.debug("<<< Exiting hoevChanged(text=%s)", text, extra={"event.action": "hoevChanged", "logrite.text": text})
            
        def prijsChanged(self,text):
            logger.warning(">>> Entering prijsChanged(text=%s)", text, extra={"event.action": "prijsChanged", "logrite.text": text})
            self.Inkoopeenheidsprijs.setText(text)
            logger.debug("<<< Exiting prijsChanged(text=%s)", text, extra={"event.action": "prijsChanged", "logrite.text": text})
        
        def startChanged(self,text):
            logger.warning(">>> Entering startChanged(text=%s)", text, extra={"event.action": "startChanged", "logrite.text": text})
            self.Levering_start.setText(text)
            logger.debug("<<< Exiting startChanged(text=%s)", text, extra={"event.action": "startChanged", "logrite.text": text})
            
        def endChanged(self, text):
            logger.warning(">>> Entering endChanged(text=%s)", text, extra={"event.action": "endChanged", "logrite.text": text})
            self.Levering_end.setText(text)
            logger.debug("<<< Exiting endChanged(text=%s)", text, extra={"event.action": "endChanged", "logrite.text": text})
          
        def returninkorder(self):
            logger.warning(">>> Entering returninkorder()", extra={"event.action": "returninkorder"})
            logger.debug("<<< Exiting returninkorder()", extra={"event.action": "returninkorder"})
            return self.Inkoopordernummer.text()
        
        def returnart(self):
            logger.warning(">>> Entering returnart()", extra={"event.action": "returnart"})
            logger.debug("<<< Exiting returnart()", extra={"event.action": "returnart"})
            return self.BestelregelArtikel.text()
        
        def returnhoev(self):
            logger.warning(">>> Entering returnhoev()", extra={"event.action": "returnhoev"})
            logger.debug("<<< Exiting returnhoev()", extra={"event.action": "returnhoev"})
            return self.BestelHoeveelheid.text()
        
        def returnprijs(self):
            logger.warning(">>> Entering returnprijs()", extra={"event.action": "returnprijs"})
            logger.debug("<<< Exiting returnprijs()", extra={"event.action": "returnprijs"})
            return self.Inkoopeenheidsprijs.text()
        
        def returnstart(self):
            logger.warning(">>> Entering returnstart()", extra={"event.action": "returnstart"})
            logger.debug("<<< Exiting returnstart()", extra={"event.action": "returnstart"})
            return self.Levering_start.text()
        
        def returnend(self):
            logger.warning(">>> Entering returnend()", extra={"event.action": "returnend"})
            logger.debug("<<< Exiting returnend()", extra={"event.action": "returnend"})
            return self.Levering_end.text()
        
        @staticmethod
        def getData(parent=None):
            logger.warning(">>> Entering getData(parent=%s)", parent, extra={"event.action": "getData"})
            dialog = Widget(parent)
            logger.debug("getData(parent=%s): dialog → %s", parent, dialog, extra={"event.action": "getData"})
            dialog.exec_()
            logger.debug("<<< Exiting getData(parent=%s)", parent, extra={"event.action": "getData"})
            return [dialog.returnart(), dialog.returnhoev(),\
                    dialog.returnprijs(), dialog.returnstart(), dialog.returnend()]  

    window = Widget()
    data = window.getData() 
    if mregel == 1 and data[0]:
        datum = str(datetime.datetime.now())
        mbestdatum = (datum[0:4]+'-'+datum[8:10]+'-'+datum[5:7])
        metadata = MetaData()
        orders_inkoop = Table('orders_inkoop', metadata,
            Column('orderinkoopID', Integer(), primary_key=True),
            Column('leverancierID', None, ForeignKey('leveranciers.c.leverancierID')),
            Column('besteldatum', String))
        engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
        conn = engine.connect()
        mbestdatum = (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))[0:10]
        ins = insert(orders_inkoop).values(orderinkoopID = minkordnr, leverancierID =\
                    mlevnr, besteldatum = mbestdatum)
        conn.execute(ins)
    elif mregel == 0:
        mregel = 1
    if data[0]: 
        martikelnr = int(data[0])
    else:
        martikelnr = 0
    metadata = MetaData()
    artikelen = Table('artikelen', metadata,
        Column('artikelID', Integer(), primary_key=True),
        Column('bestelstatus', Boolean))
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    conn = engine.connect()
    s = select([artikelen]).where(artikelen.c.artikelID == martikelnr)
    rpart=conn.execute(s).first()
    if rpart and rpart[1] == False:
        reedsBesteld()
        inkoopRegels(m_email, rplev, mregel)
    if rpart and data[1] and data[2] and data[3]:
        martikelnr = int(data[0])
        mhoev = float(data[1])
        mprijs = float(data[2])
        mleverstart = data[3]
        if data[4]:
            mlevereind = data[4]
        else:
            mlevereind = data[3]
    else:
        foutArtikel()
        inkoopRegels(m_email, rplev, mregel)
    
    metadata = MetaData()
    orders_inkoop_artikelen = Table('orders_inkoop_artikelen', metadata,
        Column('ordartlevID', Integer(), primary_key=True),
        Column('artikelID', None, ForeignKey('artikelen.artikelID')),
        Column('orderinkoopID', None, ForeignKey('orders_inkoop.order_inkoopID')),
        Column('bestelaantal', Float),
        Column('inkoopprijs', Float),
        Column('levering_start', String),
        Column('levering_eind', String),
        Column('regel', Integer))
    artikelen = Table('artikelen', metadata,
        Column('artikelID', Integer, primary_key=True),
        Column('bestelsaldo', Float),
        Column('bestelstatus', Boolean),
        Column('art_voorraad', Float),
        Column('reserveringsaldo', Float))
    materiaallijsten = Table('materiaallijsten', metadata,
        Column('matlijstID', Integer, primary_key=True),
        Column('artikelID', None, ForeignKey('artikelen.artikelID')),
        Column('orderinkoopID', Integer),
        Column('hoeveelheid', Float),
        Column('reserverings_datum', String),
        Column('levertijd_begin', String),
        Column('levertijd_end', String))
 
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    conn = engine.connect()
    try:
        mordlevnr=(conn.execute(select([func.max(orders_inkoop_artikelen.c.ordartlevID,\
            type_=Integer)])).scalar())
        mordlevnr += 1
    except:
        mordlevnr = 1
    mlevnr = minkgeg[1]
          
    insrgl = insert(orders_inkoop_artikelen).values(ordartlevID = mordlevnr,\
                 orderinkoopID = minkordnr, artikelID = martikelnr,\
                 bestelaantal = mhoev, inkoopprijs = mprijs, levering_start = mleverstart,\
                 levering_eind = mlevereind, regel = mregel)
    conn.execute(insrgl)
    selart1 = select([artikelen]).where(artikelen.c.artikelID == martikelnr)
    rpart1 = conn.execute(selart1).first()
    mressaldo = rpart1[4]
    martvrd = rpart1[3]
    mbestsaldo = rpart1[1]
     
    selmat = select([materiaallijsten]).where(and_(materiaallijsten.c.artikelID == martikelnr,\
            materiaallijsten.c.orderinkoopID == 0))
    rpmat = conn.execute(selmat)
    mbehoefte = martvrd + mbestsaldo +mhoev - mressaldo
    if mbehoefte >= 0:
        if rpart1:
            updart = update(artikelen).where(and_(orders_inkoop_artikelen.c.artikelID == \
                  artikelen.c.artikelID, artikelen.c.artikelID == martikelnr))\
                  .values(bestelsaldo = artikelen.c.bestelsaldo + mhoev, bestelstatus = False)
            conn.execute(updart)
            mregel += 1
        else:
            foutInvoer()
            inkoopRegels(m_email, rplev, mregel)
    for row in rpmat:
        if mbehoefte >= 0:
            updmat = update(materiaallijsten).where(materiaallijsten.c.artikelID\
              == martikelnr).values(orderinkoopID = minkordnr, levertijd_begin\
              = mleverstart, levertijd_end = mlevereind) 
            conn.execute(updmat)
        else:
            if mregel == 1:
                mregel = 0
            onvBesteld(-mbehoefte)
            inkoopRegels(m_email, rplev, mregel)
            
    invoerOk(mregel-1)
    conn.close
    inkoopRegels(m_email, rplev, mregel)