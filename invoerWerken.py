from login import hoofdMenu
import datetime
from PyQt5.QtGui import QRegExpValidator, QFont, QPixmap, QIcon
from PyQt5.QtCore import Qt, QRegExp
from PyQt5.QtWidgets import QLabel, QPushButton,QGridLayout,\
     QMessageBox, QDialog, QLineEdit 
import logging
logger = logging.getLogger(__name__)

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

def bepaalWerknr():
    logger.warning(">>> Entering bepaalWerknr()", extra={"event.action": "bepaalWerknr"})
    from sqlalchemy import (Table, Column, Integer, MetaData, create_engine)
    from sqlalchemy.sql import select, func
    metadata = MetaData()
    logger.debug("bepaalWerknr(): metadata → %s", metadata, extra={"event.action": "bepaalWerknr"})
    werken = Table('werken', metadata,
        Column('werknummerID', Integer(), primary_key=True))
    
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("bepaalWerknr(): engine → %s", engine, extra={"event.action": "bepaalWerknr"})
    conn = engine.connect()
    logger.debug("bepaalWerknr(): conn → %s", conn, extra={"event.action": "bepaalWerknr"})
    try:
        mwerknr=(conn.execute(select([func.max(werken.c.werknummerID,\
                type_=Integer)])).scalar())
        mwerknr=int(maak11proef(mwerknr))
    except:
        logger.error("Exception in bepaalWerknr()", exc_info=True, extra={"event.action": "bepaalWerknr", "event.category": "process"})
        mwerknr = 800000006
    logger.debug("<<< Exiting bepaalWerknr()", extra={"event.action": "bepaalWerknr"})
    return(mwerknr)

def jaarweek():
    logger.warning(">>> Entering jaarweek()", extra={"event.action": "jaarweek"})
    dt = datetime.datetime.now()
    logger.debug("jaarweek(): dt → %s", dt, extra={"event.action": "jaarweek"})
    week = str('0'+str(dt.isocalendar()[1]))[-2:]
    logger.debug("jaarweek(): week → %s", week, extra={"event.action": "jaarweek"})
    jaar = str(dt.isocalendar()[0])
    logger.debug("jaarweek(): jaar → %s", jaar, extra={"event.action": "jaarweek"})
    jrwk = jaar+week
    logger.debug("<<< Exiting jaarweek()", extra={"event.action": "jaarweek"})
    return(jrwk)
    
def foutInvoer():
    logger.warning(">>> Entering foutInvoer()", extra={"event.action": "foutInvoer"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Critical)
    msg.setText('Required fields\nnot all entered!')
    msg.setWindowTitle('Incorrect Input')
    logger.debug("foutInvoer(): msg → %s", msg, extra={"event.action": "foutInvoer"})
    msg.exec_()
    logger.debug("<<< Exiting foutInvoer()", extra={"event.action": "foutInvoer"})
   
def Invoer():
    logger.warning(">>> Entering Invoer()", extra={"event.action": "Invoer"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Information)
    msg.setText('Insert successful!')
    msg.setWindowTitle('Work number data')
    logger.debug("Invoer(): msg → %s", msg, extra={"event.action": "Invoer"})
    msg.exec_()
    logger.debug("<<< Exiting Invoer()", extra={"event.action": "Invoer"})

def windowSluit(self, m_email):
    logger.warning(">>> Entering windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    self.close()
    hoofdMenu(m_email)
    logger.debug("<<< Exiting windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})

def invWerk(m_email):                                   
    logger.warning(">>> Entering invWerk(m_email=<redacted>)", extra={"event.action": "invWerk"})
    class Widget(QDialog):
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            logger.warning(">>> Entering __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            self.setWindowTitle("Input works")
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
                                  
            self.setFont(QFont('Arial', 10))
                                                 
            self.Omschrijving = QLabel()
            logger.debug("__init__(parent=%s): self.Omschrijving → %s", parent, self.Omschrijving, extra={"event.action": "__init__"})
            q1Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q1Edit → %s", parent, q1Edit, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): q1Edit → %s", self, parent, q1Edit, extra={"event.action": "__init__"})
            q1Edit.setFont(QFont("Arial",10))
            q1Edit.textChanged.connect(self.q1Changed) 
            reg_ex = QRegExp("^.{0,49}$")
            logger.debug("__init__(parent=%s): reg_ex → %s", parent, reg_ex, extra={"event.action": "__init__"})
            input_validator = QRegExpValidator(reg_ex, q1Edit)
            logger.debug("__init__(parent=%s): input_validator → %s", parent, input_validator, extra={"event.action": "__init__"})
            q1Edit.setValidator(input_validator)
                            
            self.Aanneemsom = QLabel()
            logger.debug("__init__(parent=%s): self.Aanneemsom → %s", parent, self.Aanneemsom, extra={"event.action": "__init__"})
            q2Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q2Edit → %s", parent, q2Edit, extra={"event.action": "__init__"})
            q2Edit.setFixedWidth(150)
            q2Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q2Edit → %s", self, parent, q2Edit, extra={"event.action": "__init__"})
            q2Edit.textChanged.connect(self.q2Changed) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, q2Edit)
            q2Edit.setValidator(input_validator)

            self.Huisvesting = QLabel()
            logger.debug("__init__(parent=%s): self.Huisvesting → %s", parent, self.Huisvesting, extra={"event.action": "__init__"})
            q5Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q5Edit → %s", parent, q5Edit, extra={"event.action": "__init__"})
            q5Edit.setFixedWidth(150)
            q5Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q5Edit → %s", self, parent, q5Edit, extra={"event.action": "__init__"})
            q5Edit.textChanged.connect(self.q5Changed) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, q5Edit)
            q5Edit.setValidator(input_validator)
            
            self.Leiding = QLabel()
            logger.debug("__init__(parent=%s): self.Leiding → %s", parent, self.Leiding, extra={"event.action": "__init__"})
            q6Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q6Edit → %s", parent, q6Edit, extra={"event.action": "__init__"})
            q6Edit.setFixedWidth(150)
            q6Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q6Edit → %s", self, parent, q6Edit, extra={"event.action": "__init__"})
            q6Edit.textChanged.connect(self.q6Changed) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, q6Edit)
            q6Edit.setValidator(input_validator)
            
            self.Inhuur = QLabel()
            logger.debug("__init__(parent=%s): self.Inhuur → %s", parent, self.Inhuur, extra={"event.action": "__init__"})
            q7Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q7Edit → %s", parent, q7Edit, extra={"event.action": "__init__"})
            q7Edit.setFixedWidth(150)
            q7Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q7Edit → %s", self, parent, q7Edit, extra={"event.action": "__init__"})
            q7Edit.textChanged.connect(self.q7Changed) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, q7Edit)
            q7Edit.setValidator(input_validator)
            
            self.Vervoer = QLabel()
            logger.debug("__init__(parent=%s): self.Vervoer → %s", parent, self.Vervoer, extra={"event.action": "__init__"})
            q8Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q8Edit → %s", parent, q8Edit, extra={"event.action": "__init__"})
            q8Edit.setFixedWidth(150)
            q8Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q8Edit → %s", self, parent, q8Edit, extra={"event.action": "__init__"})
            q8Edit.textChanged.connect(self.q8Changed) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, q8Edit)
            q8Edit.setValidator(input_validator)
            
            self.Grondverzet = QLabel()
            logger.debug("__init__(parent=%s): self.Grondverzet → %s", parent, self.Grondverzet, extra={"event.action": "__init__"})
            q11Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q11Edit → %s", parent, q11Edit, extra={"event.action": "__init__"})
            q11Edit.setFixedWidth(150)
            q11Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q11Edit → %s", self, parent, q11Edit, extra={"event.action": "__init__"})
            q11Edit.textChanged.connect(self.q11Changed) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, q11Edit)
            q11Edit.setValidator(input_validator)
            
            self.Overig = QLabel()
            logger.debug("__init__(parent=%s): self.Overig → %s", parent, self.Overig, extra={"event.action": "__init__"})
            q12Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q12Edit → %s", parent, q12Edit, extra={"event.action": "__init__"})
            q12Edit.setFixedWidth(150)
            q12Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q12Edit → %s", self, parent, q12Edit, extra={"event.action": "__init__"})
            q12Edit.textChanged.connect(self.q12Changed) 
            reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
            input_validator = QRegExpValidator(reg_ex, q12Edit)
            q12Edit.setValidator(input_validator)

            self.StartWerk = QLabel()
            logger.debug("__init__(parent=%s): self.StartWerk → %s", parent, self.StartWerk, extra={"event.action": "__init__"})
            q23Edit = QLineEdit()
            logger.debug("__init__(parent=%s): q23Edit → %s", parent, q23Edit, extra={"event.action": "__init__"})
            q23Edit.setFixedWidth(80)
            q23Edit.setFont(QFont("Arial",10))
            logger.debug("__init__(self=%s,parent=%s): q23Edit → %s", self, parent, q23Edit, extra={"event.action": "__init__"})
            q23Edit.textChanged.connect(self.q23Changed) 
            reg_ex = QRegExp("^[2]{1}[0]{1}[0-9]{2}[0-5]{1}[0-9]{1}$")
            input_validator = QRegExpValidator(reg_ex, q23Edit)
            q23Edit.setValidator(input_validator)
         
            grid = QGridLayout()
            logger.debug("__init__(parent=%s): grid → %s", parent, grid, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): grid → %s", self, parent, grid, extra={"event.action": "__init__"})
            grid.setSpacing(20)
            
            lbl1 = QLabel('Work number')
            logger.debug("__init__(parent=%s): lbl1 → %s", parent, lbl1, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl1 → %s", self, parent, lbl1, extra={"event.action": "__init__"})
            lbl1.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl1, 1, 0)
            
            lbl2 = QLabel(str(bepaalWerknr()))
            logger.debug("__init__(parent=%s): lbl2 → %s", parent, lbl2, extra={"event.action": "__init__"})
            grid.addWidget(lbl2, 1, 1)
                   
            lbl3 = QLabel('Description')
            logger.debug("__init__(parent=%s): lbl3 → %s", parent, lbl3, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl3 → %s", self, parent, lbl3, extra={"event.action": "__init__"})
            lbl3.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl3, 2, 0)
            grid.addWidget(q1Edit, 2, 1, 1, 3)

            lbl4 = QLabel('Contract price')
            logger.debug("__init__(parent=%s): lbl4 → %s", parent, lbl4, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl4 → %s", self, parent, lbl4, extra={"event.action": "__init__"})
            lbl4.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl4, 3, 0)
            grid.addWidget(q2Edit, 3, 1)

            lbl7 = QLabel('Provisional Work / Provisional Sum')
            logger.debug("__init__(parent=%s): lbl7 → %s", parent, lbl7, extra={"event.action": "__init__"})
            lbl7.setStyleSheet("font: 12pt Comic Sans MS; color: #000000")
            lbl7.setAlignment(Qt.AlignCenter)
            logger.debug("__init__(self=%s,parent=%s): lbl7 → %s", self, parent, lbl7, extra={"event.action": "__init__"})
            grid.addWidget(lbl7, 4, 0, 1, 4)

            lbl7 = QLabel('Housing')
            lbl7.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl7, 5, 0)
            grid.addWidget(q5Edit, 5, 1)
            
            lbl8 = QLabel('Direction')
            logger.debug("__init__(parent=%s): lbl8 → %s", parent, lbl8, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl8 → %s", self, parent, lbl8, extra={"event.action": "__init__"})
            lbl8.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl8, 6, 0)
            grid.addWidget(q6Edit, 6, 1)
            
            lbl9 = QLabel('Hiring')
            logger.debug("__init__(parent=%s): lbl9 → %s", parent, lbl9, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl9 → %s", self, parent, lbl9, extra={"event.action": "__init__"})
            lbl9.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl9, 7, 0)
            grid.addWidget(q7Edit, 7, 1)
            
            lbl10 = QLabel('Transport')
            logger.debug("__init__(parent=%s): lbl10 → %s", parent, lbl10, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl10 → %s", self, parent, lbl10, extra={"event.action": "__init__"})
            lbl10.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl10, 5, 2)
            grid.addWidget(q8Edit, 5, 3)
            
            lbl13 = QLabel('Earth moving')
            logger.debug("__init__(parent=%s): lbl13 → %s", parent, lbl13, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl13 → %s", self, parent, lbl13, extra={"event.action": "__init__"})
            lbl13.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl13, 6, 2)
            grid.addWidget(q11Edit, 6, 3)
            
            lbl14 = QLabel('Remaining')
            logger.debug("__init__(parent=%s): lbl14 → %s", parent, lbl14, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl14 → %s", self, parent, lbl14, extra={"event.action": "__init__"})
            lbl14.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl14, 7, 2)
            grid.addWidget(q12Edit, 7, 3)
            
            lblwk = QLabel('Status-YearWeek')
            logger.debug("__init__(parent=%s): lblwk → %s", parent, lblwk, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lblwk → %s", self, parent, lblwk, extra={"event.action": "__init__"})
            lblwk.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lblwk, 1, 2)
            
            lblst = QLabel('A  '+str(jaarweek()))
            logger.debug("__init__(parent=%s): lblst → %s", parent, lblst, extra={"event.action": "__init__"})
            grid.addWidget(lblst, 1, 3)

            lbl25 = QLabel('Startweek work')
            logger.debug("__init__(parent=%s): lbl25 → %s", parent, lbl25, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl25 → %s", self, parent, lbl25, extra={"event.action": "__init__"})
            lbl25.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            grid.addWidget(lbl25, 3, 2)
            grid.addWidget(q23Edit, 3, 3)
           
            lbl = QLabel()
            logger.debug("__init__(parent=%s): lbl → %s", parent, lbl, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): lbl → %s", self, parent, lbl, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/verbinding.jpg')
            logger.debug("__init__(parent=%s): pixmap → %s", parent, pixmap, extra={"event.action": "__init__"})
            lbl.setPixmap(pixmap)
            grid.addWidget(lbl, 0, 0, 1, 2)
            
            logo = QLabel()
            logger.debug("__init__(parent=%s): logo → %s", parent, logo, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/logo.jpg')
            logo.setPixmap(pixmap)
            logger.debug("__init__(self=%s,parent=%s): logo → %s", self, parent, logo, extra={"event.action": "__init__"})
            grid.addWidget(logo , 0, 3, 1 , 1, Qt.AlignRight )
                                            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 11, 0, 1, 4, Qt.AlignCenter)
              
            self.setLayout(grid)
            self.setGeometry(600, 100, 150, 150)
    
            applyBtn = QPushButton('Insert')
            logger.debug("__init__(parent=%s): applyBtn → %s", parent, applyBtn, extra={"event.action": "__init__"})
            applyBtn.clicked.connect(self.accept)
    
            grid.addWidget(applyBtn, 14, 3, 1, 1, Qt.AlignCenter)
            applyBtn.setFont(QFont("Arial",10))
            applyBtn.setFixedWidth(120)
            applyBtn.setStyleSheet("color: black;  background-color: gainsboro")
            logger.debug("__init__(self=%s,parent=%s): applyBtn → %s", self, parent, applyBtn, extra={"event.action": "__init__"})
            
            sluitBtn = QPushButton('Close')
            logger.debug("__init__(parent=%s): sluitBtn → %s", parent, sluitBtn, extra={"event.action": "__init__"})
            sluitBtn.clicked.connect(lambda: windowSluit(self, m_email))
    
            grid.addWidget(sluitBtn, 14, 2, 1, 1, Qt.AlignRight)
            sluitBtn.setFont(QFont("Arial",10))
            sluitBtn.setFixedWidth(120)
            logger.debug("<<< Exiting __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): sluitBtn → %s", self, parent, sluitBtn, extra={"event.action": "__init__"})
            sluitBtn.setStyleSheet("color: black;  background-color: gainsboro")
                                 
        def q1Changed(self,text):
            logger.warning(">>> Entering q1Changed(text=%s)", text, extra={"event.action": "q1Changed", "logrite.text": text})
            self.Omschrijving.setText(text)
            logger.debug("<<< Exiting q1Changed(text=%s)", text, extra={"event.action": "q1Changed", "logrite.text": text})
    
        def q2Changed(self,text):
            logger.warning(">>> Entering q2Changed(text=%s)", text, extra={"event.action": "q2Changed", "logrite.text": text})
            self.Aanneemsom.setText(text)
            logger.debug("<<< Exiting q2Changed(text=%s)", text, extra={"event.action": "q2Changed", "logrite.text": text})

        def q5Changed(self,text):
            logger.warning(">>> Entering q5Changed(text=%s)", text, extra={"event.action": "q5Changed", "logrite.text": text})
            self.Huisvesting.setText(text)
            logger.debug("<<< Exiting q5Changed(text=%s)", text, extra={"event.action": "q5Changed", "logrite.text": text})
            
        def q6Changed(self,text):
            logger.warning(">>> Entering q6Changed(text=%s)", text, extra={"event.action": "q6Changed", "logrite.text": text})
            self.Leiding.setText(text)
            logger.debug("<<< Exiting q6Changed(text=%s)", text, extra={"event.action": "q6Changed", "logrite.text": text})
            
        def q7Changed(self,text):
            logger.warning(">>> Entering q7Changed(text=%s)", text, extra={"event.action": "q7Changed", "logrite.text": text})
            self.Inhuur.setText(text)
            logger.debug("<<< Exiting q7Changed(text=%s)", text, extra={"event.action": "q7Changed", "logrite.text": text})
            
        def q8Changed(self,text):
            logger.warning(">>> Entering q8Changed(text=%s)", text, extra={"event.action": "q8Changed", "logrite.text": text})
            self.Vervoer.setText(text)
            logger.debug("<<< Exiting q8Changed(text=%s)", text, extra={"event.action": "q8Changed", "logrite.text": text})

        def q11Changed(self,text):
            logger.warning(">>> Entering q11Changed(text=%s)", text, extra={"event.action": "q11Changed", "logrite.text": text})
            self.Grondverzet.setText(text)
            logger.debug("<<< Exiting q11Changed(text=%s)", text, extra={"event.action": "q11Changed", "logrite.text": text})
            
        def q12Changed(self,text):
            logger.warning(">>> Entering q12Changed(text=%s)", text, extra={"event.action": "q12Changed", "logrite.text": text})
            self.Overig.setText(text)
            logger.debug("<<< Exiting q12Changed(text=%s)", text, extra={"event.action": "q12Changed", "logrite.text": text})

        def q23Changed(self,text):
            logger.warning(">>> Entering q23Changed(text=%s)", text, extra={"event.action": "q23Changed", "logrite.text": text})
            self.StartWerk.setText(text)
            logger.debug("<<< Exiting q23Changed(text=%s)", text, extra={"event.action": "q23Changed", "logrite.text": text})
                 
        def returnq1(self):
            logger.warning(">>> Entering returnq1()", extra={"event.action": "returnq1"})
            logger.debug("<<< Exiting returnq1()", extra={"event.action": "returnq1"})
            return self.Omschrijving.text()
        
        def returnq2(self):
            logger.warning(">>> Entering returnq2()", extra={"event.action": "returnq2"})
            logger.debug("<<< Exiting returnq2()", extra={"event.action": "returnq2"})
            return self.Aanneemsom.text()
        
        def returnq5(self):
            logger.warning(">>> Entering returnq5()", extra={"event.action": "returnq5"})
            logger.debug("<<< Exiting returnq5()", extra={"event.action": "returnq5"})
            return self.Huisvesting.text()
    
        def returnq6(self):
            logger.warning(">>> Entering returnq6()", extra={"event.action": "returnq6"})
            logger.debug("<<< Exiting returnq6()", extra={"event.action": "returnq6"})
            return self.Leiding.text()
        
        def returnq7(self):
            logger.warning(">>> Entering returnq7()", extra={"event.action": "returnq7"})
            logger.debug("<<< Exiting returnq7()", extra={"event.action": "returnq7"})
            return self.Inhuur.text()
              
        def returnq8(self):
            logger.warning(">>> Entering returnq8()", extra={"event.action": "returnq8"})
            logger.debug("<<< Exiting returnq8()", extra={"event.action": "returnq8"})
            return self.Vervoer.text()

        def returnq11(self):
            logger.warning(">>> Entering returnq11()", extra={"event.action": "returnq11"})
            logger.debug("<<< Exiting returnq11()", extra={"event.action": "returnq11"})
            return self.Grondverzet.text()
        
        def returnq12(self):
            logger.warning(">>> Entering returnq12()", extra={"event.action": "returnq12"})
            logger.debug("<<< Exiting returnq12()", extra={"event.action": "returnq12"})
            return self.Overig.text()
        
        def returnq23(self):
            logger.warning(">>> Entering returnq23()", extra={"event.action": "returnq23"})
            logger.debug("<<< Exiting returnq23()", extra={"event.action": "returnq23"})
            return self.StartWerk.text()
     
        @staticmethod
        def getData(parent=None):
            logger.warning(">>> Entering getData(parent=%s)", parent, extra={"event.action": "getData"})
            dialog = Widget(parent)
            logger.debug("getData(parent=%s): dialog → %s", parent, dialog, extra={"event.action": "getData"})
            dialog.exec_()
            logger.debug("<<< Exiting getData(parent=%s)", parent, extra={"event.action": "getData"})
            return [dialog.returnq1(), dialog.returnq2(),dialog.returnq5(), dialog.returnq6(),\
                    dialog.returnq7(), dialog.returnq8(), dialog.returnq11(), dialog.returnq12(),dialog.returnq23()]
                          
    window = Widget()
    data = window.getData()
    if data[0]:
        ms0 = str(data[0])
    else:
        foutInvoer()
        invWerk(m_email)
    if data[1]:
        mf1 = float(data[1])
    else:
        mf1 = 0
    if data[2]:
        mf2 = float(data[2])
    else:
        mf2 = 0   
    if data[3]:
        mf3 = float(data[3])
    else:
        mf3 = 0
    if data[4]:
        mf4 = float(data[4])
    else:
        mf4 = 0
    if data[5]:
        mf5 = float(data[5])
    else:
        mf5 = 0
    if data[6]:
        mf6 = float(data[6])
    else:
        mf6 = 0
    if data[7]:
        mf7 = float(data[7])
    else:
        mf7 = 0
    if data[8]:
        mf8 = str(data[8])
    else:
        mf8 = ''
        
    from sqlalchemy import (Table, Column, Integer, String, MetaData, create_engine, Float)
    from sqlalchemy.sql import insert
    
    metadata = MetaData()
    werken = Table('werken', metadata,
        Column('werknummerID', Integer(), primary_key=True),
        Column('werkomschrijving', String(50)),
        Column('voortgangstatus', String(1)),
        Column('statusweek',  String(6)),
        Column('aanneemsom', Float),
        Column('begr_materialen', Float),
        Column('begr_materieel', Float),
        Column('begr_huisv', Float),
        Column('begr_leiding', Float),
        Column('begr_inhuur', Float),
        Column('begr_vervoer', Float),
        Column('begr_beton_bvl', Float),
        Column('begr_kabelwerk', Float),
        Column('begr_grondverzet', Float),
        Column('begr_overig', Float),
        Column('begr_constr_uren', Float),
        Column('begr_mont_uren', Float),
        Column('begr_retourlas_uren', Float),
        Column('begr_telecom_uren', Float),
        Column('begr_bfi_uren', Float),
        Column('begr_bvl_uren', Float),
        Column('begr_spoorleg_uren', Float),
        Column('begr_spoorlas_uren', Float),
        Column('begr_reis_uren', Float),
        Column('begr_lonen', Float),
        Column('startweek', String))
               
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    metadata.create_all(engine)
    conn = engine.connect()
    inswrk = insert(werken).values(
    werknummerID=bepaalWerknr(),  
    werkomschrijving=ms0,
    voortgangstatus='A',
    statusweek=jaarweek(),
    aanneemsom=mf1,
    begr_huisv=mf2,
    begr_leiding=mf3,
    begr_inhuur=mf4,
    begr_vervoer=mf5,
    begr_grondverzet=mf6,
    begr_overig=mf7,
    startweek=mf8)
     
    result = conn.execute(inswrk)
    inswrk.bind = engine
    result.inserted_primary_key
    result.close
    conn.close
    Invoer() 
    invWerk(m_email)