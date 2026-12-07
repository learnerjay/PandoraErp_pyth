from login import hoofdMenu
from sqlalchemy import (Table, Column, Integer, String, Float, MetaData, \
                        ForeignKey, create_engine, Boolean)
from sqlalchemy.sql import select, desc, and_
from PyQt5.QtCore import Qt, QAbstractTableModel
from PyQt5.QtGui import QFont, QPixmap, QIcon
from PyQt5.QtWidgets import QLabel, QPushButton, QWidget, QVBoxLayout,\
      QMessageBox, QDialog, QComboBox, QLineEdit, QGridLayout , QTableView 
import logging
logger = logging.getLogger(__name__)

def windowSluit(self, m_email):
    logger.warning(">>> Entering windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    self.close()
    hoofdMenu(m_email) 
    logger.debug("<<< Exiting windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
     
def ongInvoer():
    logger.warning(">>> Entering ongInvoer()", extra={"event.action": "ongInvoer"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Foutieve invoer\nzoekterm opnieuw invoeren s.v.p.!')
    msg.setWindowTitle('Urenmutaties opvragen')               
    logger.debug("ongInvoer(): msg → %s", msg, extra={"event.action": "ongInvoer"})
    msg.exec_() 
    logger.debug("<<< Exiting ongInvoer()", extra={"event.action": "ongInvoer"})

def geenRecord():
    logger.warning(">>> Entering geenRecord()", extra={"event.action": "geenRecord"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Geen record gevonden\nmaak een andere selektie s.v.p.!')
    msg.setWindowTitle('Urenmutaties opvragen')               
    logger.debug("geenRecord(): msg → %s", msg, extra={"event.action": "geenRecord"})
    msg.exec_() 
    logger.debug("<<< Exiting geenRecord()", extra={"event.action": "geenRecord"})

def foutInvoer():
    logger.warning(">>> Entering foutInvoer()", extra={"event.action": "foutInvoer"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Information)
    msg.setText('Foutieve Invoer')
    msg.setWindowTitle('Urenmutaties opvragen')               
    logger.debug("foutInvoer(): msg → %s", msg, extra={"event.action": "foutInvoer"})
    msg.exec_() 
    logger.debug("<<< Exiting foutInvoer()", extra={"event.action": "foutInvoer"})
  
def loonKeuze(m_email):
    logger.warning(">>> Entering loonKeuze(m_email=<redacted>)", extra={"event.action": "loonKeuze"})
    class Widget(QDialog):
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            logger.warning(">>> Entering __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            self.setWindowTitle("Overzicht loongegevens portal-boekhouding")
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    
            self.setFont(QFont('Times', 10))
    
            self.Keuze4 = QLabel()
            logger.debug("__init__(parent=%s): self.Keuze4 → %s", parent, self.Keuze4, extra={"event.action": "__init__"})
            k4Edit = QComboBox()
            logger.debug("__init__(parent=%s): k4Edit → %s", parent, k4Edit, extra={"event.action": "__init__"})
            k4Edit.setFixedWidth(220)
            k4Edit.setFont(QFont("Times", 10))
            k4Edit.setStyleSheet("color: black;  background-color: #F8F7EE")
            logger.debug("__init__(self=%s,parent=%s): k4Edit → %s", self, parent, k4Edit, extra={"event.action": "__init__"})
            k4Edit.addItem('         Maak uw keuze')
            k4Edit.addItem('1. Alle loongegevens')
            k4Edit.addItem('2. Soort uren categorie')
            k4Edit.addItem('3. Loongroep tot-met.')
            k4Edit.addItem('4. Periode jjjj(-mm(-dd)).')
            k4Edit.addItem('5. Werknummer.')
            k4Edit.addItem('6. Indirect/Direct I of D.')
            k4Edit.addItem('7. Op (deel) achternaam.')
            k4Edit.activated[str].connect(self.k4Changed)
            
            self.Zoekterm = QLabel()
            logger.debug("__init__(parent=%s): self.Zoekterm → %s", parent, self.Zoekterm, extra={"event.action": "__init__"})
            zktermEdit = QLineEdit()
            logger.debug("__init__(parent=%s): zktermEdit → %s", parent, zktermEdit, extra={"event.action": "__init__"})
            zktermEdit.setFixedWidth(200)
            zktermEdit.setFont(QFont("Times", 10))
            logger.debug("__init__(self=%s,parent=%s): zktermEdit → %s", self, parent, zktermEdit, extra={"event.action": "__init__"})
            zktermEdit.textChanged.connect(self.zktermChanged)
     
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
            grid.addWidget(lbl , 0, 0, 1, 2)
                                  
            grid.addWidget(k4Edit, 1, 1)
            lbl1 = QLabel('Zoekterm')  
            logger.debug("__init__(parent=%s): lbl1 → %s", parent, lbl1, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl1 → %s", self, parent, lbl1, extra={"event.action": "__init__"})
            lbl1.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl1, 2, 0)
            grid.addWidget(zktermEdit, 2, 1)
            
            self.setLayout(grid)
            self.setGeometry(500, 300, 150, 150)
            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 4, 0, 1, 2, Qt.AlignCenter)
            
            logo = QLabel()
            logger.debug("__init__(parent=%s): logo → %s", parent, logo, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/logo.jpg')
            logo.setPixmap(pixmap)
            logger.debug("__init__(self=%s,parent=%s): logo → %s", self, parent, logo, extra={"event.action": "__init__"})
            grid.addWidget(logo , 0, 1, 1, 1, Qt.AlignRight)
    
            applyBtn = QPushButton('Zoeken')
            logger.debug("__init__(parent=%s): applyBtn → %s", parent, applyBtn, extra={"event.action": "__init__"})
            applyBtn.clicked.connect(self.accept)
    
            grid.addWidget(applyBtn, 3, 1, 1 , 1, Qt.AlignRight)
            applyBtn.setFont(QFont("Arial", 10))
            applyBtn.setFixedWidth(110)
            applyBtn.setStyleSheet("color: black;  background-color: gainsboro")
            logger.debug("__init__(self=%s,parent=%s): applyBtn → %s", self, parent, applyBtn, extra={"event.action": "__init__"})
            
            cancelBtn = QPushButton('Sluiten')
            logger.debug("__init__(parent=%s): cancelBtn → %s", parent, cancelBtn, extra={"event.action": "__init__"})
            cancelBtn.clicked.connect(lambda: windowSluit(self, m_email))
    
            grid.addWidget(cancelBtn, 3, 1)
            cancelBtn.setFont(QFont("Arial",10))
            cancelBtn.setFixedWidth(100)
            logger.debug("<<< Exiting __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): cancelBtn → %s", self, parent, cancelBtn, extra={"event.action": "__init__"})
            cancelBtn.setStyleSheet("color: black;  background-color: gainsboro")
                    
        def k4Changed(self, text):
            logger.warning(">>> Entering k4Changed(text=%s)", text, extra={"event.action": "k4Changed", "logrite.text": text})
            self.Keuze4.setText(text)
            logger.debug("<<< Exiting k4Changed(text=%s)", text, extra={"event.action": "k4Changed", "logrite.text": text})
            
        def zktermChanged(self, text):
            logger.warning(">>> Entering zktermChanged(text=%s)", text, extra={"event.action": "zktermChanged", "logrite.text": text})
            self.Zoekterm.setText(text)
            logger.debug("<<< Exiting zktermChanged(text=%s)", text, extra={"event.action": "zktermChanged", "logrite.text": text})
 
        def returnk4(self):
            logger.warning(">>> Entering returnk4()", extra={"event.action": "returnk4"})
            logger.debug("<<< Exiting returnk4()", extra={"event.action": "returnk4"})
            return self.Keuze4.text()
        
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
            return [dialog.returnk4(), dialog.returnzkterm()]       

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
    toonMutaties(keuze, zoekterm, m_email)

def toonMutaties(keuze, zoekterm, m_email):
    logger.warning(">>> Entering toonMutaties(keuze=%s,zoekterm=%s,m_email=<redacted>)", keuze, zoekterm, extra={"event.action": "toonMutaties", "logrite.keuze": keuze, "logrite.zoekterm": zoekterm})
    import validZt
    metadata = MetaData()
    logger.debug("toonMutaties(keuze=%s,zoekterm=%s,m_email=<redacted>): metadata → %s", keuze, zoekterm, metadata, extra={"event.action": "toonMutaties", "logrite.keuze": keuze, "logrite.zoekterm": zoekterm})
    accounts = Table('accounts', metadata,
        Column('accountID', Integer, primary_key=True),
        Column('voornaam', String),
        Column('tussenvoegsel', String),
        Column('achternaam', String))
    werknemers = Table('werknemers', metadata,
        Column('werknemerID', Integer(), primary_key=True),
        Column('accountID', None, ForeignKey('accounts.accountID')),
        Column('loonID', None, ForeignKey('lonen.loonID')))
    wrkwnrln = Table('wrkwnrln', metadata,
        Column('wrkwnrurenID', Integer, primary_key=True),
        Column('werknemerID', None, ForeignKey('werknemers.werknemerID')),
        Column('werknummerID', Integer),
        Column('boekdatum', String(6)),
        Column('aantaluren', Float),
        Column('soort', String),
        Column('meerwerkstatus', Boolean),
        Column('bruto_loonbedrag', Float))
    lonen = Table('lonen', metadata,
        Column('loonID', Integer, primary_key=True),
        Column('tabelloon', Float),
        Column('werkuur', Float),
        Column('reisuur', Float),
        Column('direct', Boolean))
     
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("toonMutaties(keuze=%s,zoekterm=%s,m_email=<redacted>): engine → %s", keuze, zoekterm, engine, extra={"event.action": "toonMutaties", "logrite.keuze": keuze, "logrite.zoekterm": zoekterm})
    con = engine.connect()
    logger.debug("toonMutaties(keuze=%s,zoekterm=%s,m_email=<redacted>): con → %s", keuze, zoekterm, con, extra={"event.action": "toonMutaties", "logrite.keuze": keuze, "logrite.zoekterm": zoekterm})
    if keuze == 1:
        columns = [accounts.c.accountID, accounts.c.voornaam, accounts.c.tussenvoegsel,\
               accounts.c.achternaam, lonen.c.loonID, lonen.c.tabelloon, lonen.c.reisuur,\
               wrkwnrln.c.aantaluren, wrkwnrln.c.soort,wrkwnrln.c.bruto_loonbedrag, \
               wrkwnrln.c.werknummerID, wrkwnrln.c.boekdatum, wrkwnrln.c.meerwerkstatus]
        loonuren = select(columns).where(and_(accounts.c.accountID == werknemers.c.accountID,\
                 werknemers.c.werknemerID == wrkwnrln.c.werknemerID,\
                 lonen.c.loonID == werknemers.c.loonID))
        loonuren = loonuren.select_from(wrkwnrln.join(werknemers).join(lonen).join(accounts))\
               .order_by(accounts.c.accountID, desc(wrkwnrln.c.boekdatum))
    elif keuze == 2 and validZt.zt(zoekterm, 24):
        columns = [accounts.c.accountID, accounts.c.voornaam, accounts.c.tussenvoegsel,\
               accounts.c.achternaam, lonen.c.loonID, lonen.c.tabelloon, lonen.c.reisuur,\
               wrkwnrln.c.aantaluren, wrkwnrln.c.soort,wrkwnrln.c.bruto_loonbedrag, \
               wrkwnrln.c.werknummerID, wrkwnrln.c.boekdatum, wrkwnrln.c.meerwerkstatus]   
        loonuren = select(columns).where(and_(accounts.c.accountID == werknemers.c.accountID,\
          werknemers.c.werknemerID == wrkwnrln.c.werknemerID,\
          lonen.c.loonID == werknemers.c.loonID, wrkwnrln.c.soort.ilike('%'+zoekterm+'%')))
        loonuren = loonuren.select_from(wrkwnrln.join(werknemers).join(lonen).join(accounts))\
               .order_by(accounts.c.achternaam, desc(wrkwnrln.c.boekdatum))
    elif keuze == 3 and validZt.zt(zoekterm, 23):
        zoekterm = zoekterm.split('-')
        zk1 = int(zoekterm[0])
        logger.debug("toonMutaties(keuze=%s,zoekterm=%s,m_email=<redacted>): zk1 → %s", keuze, zoekterm, zk1, extra={"event.action": "toonMutaties", "logrite.keuze": keuze, "logrite.zoekterm": zoekterm})
        zk2 = int(zoekterm[1])
        logger.debug("toonMutaties(keuze=%s,zoekterm=%s,m_email=<redacted>): zk2 → %s", keuze, zoekterm, zk2, extra={"event.action": "toonMutaties", "logrite.keuze": keuze, "logrite.zoekterm": zoekterm})
        columns = [accounts.c.accountID, accounts.c.voornaam, accounts.c.tussenvoegsel,\
               accounts.c.achternaam, lonen.c.loonID, lonen.c.tabelloon, lonen.c.reisuur,\
               wrkwnrln.c.aantaluren, wrkwnrln.c.soort,wrkwnrln.c.bruto_loonbedrag, \
               wrkwnrln.c.werknummerID, wrkwnrln.c.boekdatum, wrkwnrln.c.meerwerkstatus]
        loonuren = select(columns).where(and_(accounts.c.accountID == werknemers.c.accountID,\
                 werknemers.c.werknemerID == wrkwnrln.c.werknemerID,\
                 lonen.c.loonID == werknemers.c.loonID,\
                 lonen.c.loonID.between(zk1, zk2)))
        loonuren = loonuren.select_from(wrkwnrln.join(werknemers).join(lonen).join(accounts))\
               .order_by(accounts.c.accountID, desc(wrkwnrln.c.boekdatum))
    elif keuze == 4 and validZt.zt(zoekterm, 10):
        columns = [accounts.c.accountID, accounts.c.voornaam, accounts.c.tussenvoegsel,\
               accounts.c.achternaam, lonen.c.loonID, lonen.c.tabelloon, lonen.c.reisuur,\
               wrkwnrln.c.aantaluren, wrkwnrln.c.soort,wrkwnrln.c.bruto_loonbedrag, \
               wrkwnrln.c.werknummerID, wrkwnrln.c.boekdatum, wrkwnrln.c.meerwerkstatus]
        loonuren = select(columns).where(and_(accounts.c.accountID == werknemers.c.accountID,\
                 werknemers.c.werknemerID == wrkwnrln.c.werknemerID,\
                 lonen.c.loonID == werknemers.c.loonID,\
                 wrkwnrln.c.boekdatum.like(zoekterm+'%')))
        loonuren = loonuren.select_from(wrkwnrln.join(werknemers).join(lonen).join(accounts))\
               .order_by(accounts.c.accountID, desc(wrkwnrln.c.boekdatum))
    elif keuze == 5  and validZt.zt(zoekterm, 21):
        zoekterm = int(zoekterm)
        columns = [accounts.c.accountID, accounts.c.voornaam, accounts.c.tussenvoegsel,\
               accounts.c.achternaam, lonen.c.loonID, lonen.c.tabelloon, lonen.c.reisuur,\
               wrkwnrln.c.aantaluren, wrkwnrln.c.soort,wrkwnrln.c.bruto_loonbedrag, \
               wrkwnrln.c.werknummerID, wrkwnrln.c.boekdatum, wrkwnrln.c.meerwerkstatus]
        loonuren = select(columns).where(and_(accounts.c.accountID == werknemers.c.accountID,\
                 werknemers.c.werknemerID == wrkwnrln.c.werknemerID,\
                 lonen.c.loonID == werknemers.c.loonID,\
                 wrkwnrln.c.werknummerID == zoekterm))
        loonuren = loonuren.select_from(wrkwnrln.join(werknemers).join(lonen).join(accounts))\
               .order_by(accounts.c.achternaam, desc(wrkwnrln.c.boekdatum))
    elif keuze == 6  and validZt.zt(zoekterm, 22):
        zoekterm=zoekterm.upper()
        if zoekterm[0] == 'I' or zoekterm == 'i':
            zoekterm = False
        else:
            zoekterm = True
        columns = [accounts.c.accountID, accounts.c.voornaam, accounts.c.tussenvoegsel,\
                 accounts.c.achternaam, lonen.c.loonID, lonen.c.tabelloon, lonen.c.reisuur,\
                 wrkwnrln.c.aantaluren, wrkwnrln.c.soort,wrkwnrln.c.bruto_loonbedrag, \
                 wrkwnrln.c.werknummerID, wrkwnrln.c.boekdatum, wrkwnrln.c.meerwerkstatus]
        loonuren = select(columns).where(and_(accounts.c.accountID == werknemers.c.accountID,\
                 werknemers.c.werknemerID == wrkwnrln.c.werknemerID,\
                 lonen.c.loonID == werknemers.c.loonID,\
                 lonen.c.direct == zoekterm))
        loonuren = loonuren.select_from(wrkwnrln.join(werknemers).join(lonen).join(accounts))\
               .order_by(accounts.c.achternaam, desc(wrkwnrln.c.boekdatum))
    elif keuze == 7:
        columns = [accounts.c.accountID, accounts.c.voornaam, accounts.c.tussenvoegsel,\
                 accounts.c.achternaam, lonen.c.loonID, lonen.c.tabelloon, lonen.c.reisuur,\
                 wrkwnrln.c.aantaluren, wrkwnrln.c.soort,wrkwnrln.c.bruto_loonbedrag, \
                 wrkwnrln.c.werknummerID, wrkwnrln.c.boekdatum, wrkwnrln.c.meerwerkstatus]
        loonuren = select(columns).where(and_(accounts.c.accountID == werknemers.c.accountID,\
                 werknemers.c.werknemerID == wrkwnrln.c.werknemerID,\
                 lonen.c.loonID == werknemers.c.loonID,\
                 accounts.c.achternaam.ilike('%'+zoekterm+'%')))
        loonuren = loonuren.select_from(wrkwnrln.join(werknemers).join(lonen).join(accounts))\
               .order_by(accounts.c.achternaam, desc(wrkwnrln.c.boekdatum))           
    else:
        ongInvoer()
        loonKeuze(m_email)
     
    if con.execute(loonuren).fetchone():
        rpwrklonen = con.execute(loonuren)
    else:
        geenRecord()
        loonKeuze(m_email)
    
    class Widget(QDialog):
        logger.debug("<<< Exiting toonMutaties(keuze=%s,zoekterm=%s,m_email=<redacted>)", keuze, zoekterm, extra={"event.action": "toonMutaties", "logrite.keuze": keuze, "logrite.zoekterm": zoekterm})
        def __init__(self, data_list, header, *args):
            logger.warning(">>> Entering __init__(data_list=%s,header=%s)", data_list, header, extra={"event.action": "__init__", "logrite.data_list": data_list})
            QWidget.__init__(self, *args,)
            self.setGeometry(10, 50, 1400, 900)
            self.setWindowTitle('Loonbetalingen opvragen')
            self.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
            self.setWindowFlags(self.windowFlags()| Qt.WindowSystemMenuHint |
                              Qt.WindowMinMaxButtonsHint)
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
            #table_view.clicked.connect(selectRow)
            #table_view.clicked.connect(showSelection)
            layout = QVBoxLayout(self)
            logger.debug("__init__(data_list=%s,header=%s): layout → %s", data_list, header, layout, extra={"event.action": "__init__", "logrite.data_list": data_list})
            layout.addWidget(table_view)
            self.setLayout(layout)
            logger.debug("<<< Exiting __init__(data_list=%s,header=%s)", data_list, header, extra={"event.action": "__init__", "logrite.data_list": data_list})
    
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
              
    header = ['Accountnummer', 'Voornaam', 'Tussenvoegsel', 'Achternaam', 'Loonschaal',\
      'Tabelloon', 'Reisuurloon','Aantal uren','Soort uren', 'Bruto-loonbedrag',\
      'Werknummer', 'Boekdatum','Meerwerkstatus']
    
    data_list=[]
    for row in rpwrklonen:
        data_list += [(row)]
        
    win = Widget(data_list, header)
    win.exec_()
    loonKeuze(m_email)