from login import hoofdMenu
from sys import platform
import os
from PyQt5.QtCore  import Qt, QRegExp
from PyQt5.QtGui import QFont, QPixmap, QIcon, QRegExpValidator
from PyQt5.QtWidgets import QDialog, QGridLayout, QLabel, QMessageBox,\
                            QComboBox, QPushButton, QLineEdit
import logging
logger = logging.getLogger(__name__)
 
def windowSluit(self, m_email):
    logger.warning(">>> Entering windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    self.close()
    hoofdMenu(m_email)
    logger.debug("<<< Exiting windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    
def geenMenu():
    logger.warning(">>> Entering geenMenu()", extra={"event.action": "geenMenu"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Geen bestandsnaam gekozen!')
    msg.setWindowTitle('Geen keuze')
    logger.debug("geenMenu(): msg → %s", msg, extra={"event.action": "geenMenu"})
    msg.exec_()
    logger.debug("<<< Exiting geenMenu()", extra={"event.action": "geenMenu"})
        
def printFile(filename, m_email, path):
    logger.warning(">>> Entering printFile(filename=%s,m_email=<redacted>,path=%s)", filename, path, extra={"event.action": "printFile", "logrite.filename": filename, "logrite.path": path})
    if platform == 'win32':
        os.startfile(path+filename, "print")
    else:
        os.system("lpr "+path+filename)
        logger.debug("<<< Exiting printFile(filename=%s,m_email=<redacted>,path=%s)", filename, path, extra={"event.action": "printFile", "logrite.filename": filename, "logrite.path": path})
        
def printing():
    logger.warning(">>> Entering printing()", extra={"event.action": "printing"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Information)
    msg.setText('Ogenblik afdrukken wordt gestart!')
    msg.setWindowTitle('Printen diverse formulieren')
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    logger.debug("printing(): msg → %s", msg, extra={"event.action": "printing"})
    msg.exec_()
    logger.debug("<<< Exiting printing()", extra={"event.action": "printing"})
    
def fileList(m_email, path):
    logger.warning(">>> Entering fileList(m_email=<redacted>,path=%s)", path, extra={"event.action": "fileList", "logrite.path": path})
    filelist = []
    for file in os.listdir(path):
        if file[-4:] == '.txt':
            filelist.append(file)
    class combo(QDialog):
        logger.debug("<<< Exiting fileList(m_email=<redacted>,path=%s)", path, extra={"event.action": "fileList", "logrite.path": path})
        def __init__(self, parent=None):
              super(combo, self).__init__(parent)
              logger.warning(">>> Entering __init__(parent=%s)", parent, extra={"event.action": "__init__"})
              self.setWindowTitle("Printen van lijsten")
              self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
              self.setFont(QFont("Arial", 10))
              grid = QGridLayout()
              logger.debug("__init__(parent=%s): grid → %s", parent, grid, extra={"event.action": "__init__"})
              logger.debug("__init__(self=%s,parent=%s): grid → %s", self, parent, grid, extra={"event.action": "__init__"})
              grid.setSpacing(20)
            
              logo = QLabel()
              logger.debug("__init__(parent=%s): logo → %s", parent, logo, extra={"event.action": "__init__"})
              logger.debug("__init__(self=%s,parent=%s): logo → %s", self, parent, logo, extra={"event.action": "__init__"})
              pixmap = QPixmap('./images/logos/logo.jpg')
              logger.debug("__init__(parent=%s): pixmap → %s", parent, pixmap, extra={"event.action": "__init__"})
              logo.setPixmap(pixmap)
              grid.addWidget(logo , 0, 2, 1, 1, Qt.AlignRight)
              
              plbl = QLabel()
              plbl = QLabel('Printen\nLijsten')
              logger.debug("__init__(parent=%s): plbl → %s", parent, plbl, extra={"event.action": "__init__"})
              plbl.setStyleSheet("color:rgba(45, 83, 115, 255); font: 20pt Comic Sans MS")
              logger.debug("__init__(self=%s,parent=%s): plbl → %s", self, parent, plbl, extra={"event.action": "__init__"})
              grid.addWidget(plbl, 0, 1)
                    
              lbl = QLabel()
              logger.debug("__init__(parent=%s): lbl → %s", parent, lbl, extra={"event.action": "__init__"})
              pixmap = QPixmap('./images/logos/verbinding.jpg')
              lbl.setPixmap(pixmap)
              logger.debug("__init__(self=%s,parent=%s): lbl → %s", self, parent, lbl, extra={"event.action": "__init__"})
              grid.addWidget(lbl, 0, 0, 1, 1)
              
              self.Keuze = QLabel()          
              logger.debug("__init__(parent=%s): self.Keuze → %s", parent, self.Keuze, extra={"event.action": "__init__"})
              self.cb = QComboBox()
              logger.debug("__init__(parent=%s): self.cb → %s", parent, self.cb, extra={"event.action": "__init__"})
              self.cb.setFixedWidth(420)
              self.cb.setFont(QFont("Arial",10))
              self.cb.setStyleSheet("color: black;  background-color: #F8F7EE")
              logger.debug("__init__(self=%s,parent=%s): cb → %s", self, parent, cb, extra={"event.action": "__init__"})
              self.cb.addItem('                                 Kies bestand')
              grid.addWidget(self.cb, 1, 0, 1, 3, Qt.AlignRight)
              
              for item in range(len(filelist)):
                  self.cb.addItem(filelist[item])
                  self.cb.model().sort(0)
                  grid.addWidget(self.cb, 1, 0, 1, 3, Qt.AlignRight)
                  
              self.cb.activated[str].connect(self.cbChanged)
              
              self.aantal = QLabel()
              logger.debug("__init__(parent=%s): self.aantal → %s", parent, self.aantal, extra={"event.action": "__init__"})
              aantalEdit = QLineEdit('1')
              logger.debug("__init__(parent=%s): aantalEdit → %s", parent, aantalEdit, extra={"event.action": "__init__"})
              aantalEdit.setStyleSheet("background: #F8F7EE")
              aantalEdit.setFixedWidth(30)
              aantalEdit.setFont(QFont("Arial",10))
              logger.debug("__init__(self=%s,parent=%s): aantalEdit → %s", self, parent, aantalEdit, extra={"event.action": "__init__"})
              aantalEdit.textChanged.connect(self.aantalChanged)
              reg_ex = QRegExp("^[0-9]{1,2}$")
              logger.debug("__init__(parent=%s): reg_ex → %s", parent, reg_ex, extra={"event.action": "__init__"})
              input_validator = QRegExpValidator(reg_ex, aantalEdit)
              logger.debug("__init__(parent=%s): input_validator → %s", parent, input_validator, extra={"event.action": "__init__"})
              aantalEdit.setValidator(input_validator)
              
              grid.addWidget(QLabel('Aantal kopieën te printen'), 3, 1, 1, 2)
              grid.addWidget(aantalEdit, 3, 2, 1, 1, Qt.AlignRight)
              
              plbl = QLabel()
              pmap = QPixmap('./images/thumbs/MG3650.jpg')
              logger.debug("__init__(parent=%s): pmap → %s", parent, pmap, extra={"event.action": "__init__"})
              plbl.setPixmap(pmap)
              grid.addWidget(plbl , 3, 0, 2, 1, Qt.AlignCenter)
                    
              cancelBtn = QPushButton('Sluiten')
              logger.debug("__init__(parent=%s): cancelBtn → %s", parent, cancelBtn, extra={"event.action": "__init__"})
              cancelBtn.clicked.connect(lambda: windowSluit(self, m_email))  
                
              grid.addWidget(cancelBtn, 4, 1, 1, 1, Qt.AlignRight)
              cancelBtn.setFont(QFont("Arial",10))
              cancelBtn.setFixedWidth(90)
              cancelBtn.setStyleSheet("color: black;  background-color: gainsboro")    
              logger.debug("__init__(self=%s,parent=%s): cancelBtn → %s", self, parent, cancelBtn, extra={"event.action": "__init__"})
              
              printBtn = QPushButton('Printen')
              logger.debug("__init__(parent=%s): printBtn → %s", parent, printBtn, extra={"event.action": "__init__"})
              printBtn.clicked.connect(self.accept)  
                
              grid.addWidget(printBtn,  4, 2)
              printBtn.setFont(QFont("Arial",10))
              printBtn.setFixedWidth(90)
              printBtn.setStyleSheet("color: black;  background-color: gainsboro")    
              logger.debug("__init__(self=%s,parent=%s): printBtn → %s", self, parent, printBtn, extra={"event.action": "__init__"})
                  
              grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 5, 0, 1, 3, Qt.AlignCenter)
                
              self.setLayout(grid)
              self.setGeometry(550, 300, 150, 150)
              logger.debug("<<< Exiting __init__(parent=%s)", parent, extra={"event.action": "__init__"})
          
        def cbChanged(self, text):
              logger.warning(">>> Entering cbChanged(text=%s)", text, extra={"event.action": "cbChanged", "logrite.text": text})
              self.Keuze.setText(text)
              logger.debug("<<< Exiting cbChanged(text=%s)", text, extra={"event.action": "cbChanged", "logrite.text": text})
              
        def aantalChanged(self, text):
             logger.warning(">>> Entering aantalChanged(text=%s)", text, extra={"event.action": "aantalChanged", "logrite.text": text})
             logger.debug("aantalChanged(self=%s,text=%s): aantal → %s", self, text, aantal, extra={"event.action": "aantalChanged", "logrite.text": text})
             self.aantal.setText(text)
             logger.debug("<<< Exiting aantalChanged(text=%s)", text, extra={"event.action": "aantalChanged", "logrite.text": text})
             
        def returncb(self):
             logger.warning(">>> Entering returncb()", extra={"event.action": "returncb"})
             logger.debug("<<< Exiting returncb()", extra={"event.action": "returncb"})
             return self.Keuze.text()
          
        def returnaant(self):
            logger.warning(">>> Entering returnaant()", extra={"event.action": "returnaant"})
            logger.debug("<<< Exiting returnaant()", extra={"event.action": "returnaant"})
            return self.aantal.text()
        
        @staticmethod
        def getData(parent=None):
            logger.warning(">>> Entering getData(parent=%s)", parent, extra={"event.action": "getData"})
            dialog = combo(parent)
            logger.debug("getData(parent=%s): dialog → %s", parent, dialog, extra={"event.action": "getData"})
            dialog.exec_()
            logger.debug("<<< Exiting getData(parent=%s)", parent, extra={"event.action": "getData"})
            return [dialog.returncb(), dialog.returnaant()]
           
    win = combo()
    data = win.getData()
    if data[0] == '' or data[0][0] == ' ':
        geenMenu()
        fileList(m_email, path)
    elif data[0]:
        if data[1]:
            mhoev = data[1] 
        else:
            mhoev = '1'
        filename = data[0]
        for x in range(0, int(mhoev)):
            printFile(filename, m_email, path)
        printing()
        fileList(m_email, path)
    else:
        fileList(m_email, path)            