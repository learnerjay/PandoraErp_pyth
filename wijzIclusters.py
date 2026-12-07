from login import hoofdMenu
from PyQt5.QtCore import Qt, QAbstractTableModel, QRegExp
from PyQt5.QtGui import QFont, QPixmap, QRegExpValidator, QIcon
from PyQt5.QtWidgets import QWidget, QTableView, QDialog, QLabel,\
         QGridLayout, QPushButton, QMessageBox, QLineEdit, QComboBox
from sqlalchemy import (Table, Column, Integer, String, Float, MetaData,\
                         create_engine)
from sqlalchemy.sql import select, update
import logging
logger = logging.getLogger(__name__)

def refresh(keuze, m_email, self):
    logger.warning(">>> Entering refresh(keuze=%s,m_email=<redacted>)", keuze, extra={"event.action": "refresh", "logrite.keuze": keuze})
    self.close()
    toonIclusters(keuze, m_email)
    logger.debug("<<< Exiting refresh(keuze=%s,m_email=<redacted>)", keuze, extra={"event.action": "refresh", "logrite.keuze": keuze})
    
def updateOK():
    logger.warning(">>> Entering updateOK()", extra={"event.action": "updateOK"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Information)
    msg.setText('Your details have been adjusted!')
    msg.setFont(QFont("Arial",10))
    msg.setWindowTitle('Insert clusters!')
    logger.debug("updateOK(): msg → %s", msg, extra={"event.action": "updateOK"})
    msg.exec_()
    logger.debug("<<< Exiting updateOK()", extra={"event.action": "updateOK"})

def invoerOK():
    logger.warning(">>> Entering invoerOK()", extra={"event.action": "invoerOK"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Information)
    msg.setText('Insert successful')
    msg.setFont(QFont("Arial",10))
    msg.setWindowTitle('Insert clusters')
    logger.debug("invoerOK(): msg → %s", msg, extra={"event.action": "invoerOK"})
    msg.exec_()
    logger.debug("<<< Exiting invoerOK()", extra={"event.action": "invoerOK"})
    
def calcBestaat():
    logger.warning(">>> Entering calcBestaat()", extra={"event.action": "calcBestaat"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setIcon(QMessageBox.Information)
    msg.setText('Calculation rule already exists\nen is settled with\ninintroduced quantity!')
    msg.setFont(QFont("Arial",10))
    msg.setWindowTitle('Insert clusters')
    logger.debug("calcBestaat(): msg → %s", msg, extra={"event.action": "calcBestaat"})
    msg.exec_()   
    logger.debug("<<< Exiting calcBestaat()", extra={"event.action": "calcBestaat"})

def windowSluit(self, m_email):
    logger.warning(">>> Entering windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
    self.close()
    hoofdMenu(m_email)
    logger.debug("<<< Exiting windowSluit(m_email=<redacted>)", extra={"event.action": "windowSluit"})
        
def geenRecord():
    logger.warning(">>> Entering geenRecord()", extra={"event.action": "geenRecord"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('No cluster found\ncreate another selection\nof create a new cluster please!')
    msg.setFont(QFont("Arial",10))
    msg.setWindowTitle('Insert clusters')
    logger.debug("geenRecord(): msg → %s", msg, extra={"event.action": "geenRecord"})
    msg.exec_() 
    logger.debug("<<< Exiting geenRecord()", extra={"event.action": "geenRecord"})
    
def ongKeuze():
    logger.warning(">>> Entering ongKeuze()", extra={"event.action": "ongKeuze"})
    msg = QMessageBox()
    msg.setStyleSheet("color: black;  background-color: gainsboro")
    msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Invalid choice')
    msg.setFont(QFont("Arial",10))
    msg.setWindowTitle('Insert clusters')
    logger.debug("ongKeuze(): msg → %s", msg, extra={"event.action": "ongKeuze"})
    msg.exec_() 
    logger.debug("<<< Exiting ongKeuze()", extra={"event.action": "ongKeuze"})
        
def zoeken(m_email):
    logger.warning(">>> Entering zoeken(m_email=<redacted>)", extra={"event.action": "zoeken"})
    class Widget(QDialog):
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            logger.warning(">>> Entering __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            self.setWindowTitle("Cluster selektion")
            self.setWindowIcon(QIcon('./images/logos/logo.jpg'))
    
            self.setFont(QFont('Arial', 10))
                              
            self.Keuze = QLabel()
            logger.debug("__init__(parent=%s): self.Keuze → %s", parent, self.Keuze, extra={"event.action": "__init__"})
            k0Edit = QComboBox()
            logger.debug("__init__(parent=%s): k0Edit → %s", parent, k0Edit, extra={"event.action": "__init__"})
            k0Edit.setFixedWidth(300)
            k0Edit.setFont(QFont("Arial",10))
            k0Edit.setStyleSheet("color: black;  background-color: #F8F7EE")
            logger.debug("__init__(self=%s,parent=%s): k0Edit → %s", self, parent, k0Edit, extra={"event.action": "__init__"})
            k0Edit.addItem('          Cluster Groups Sort Key')
            k0Edit.addItem('0. Alle Clusters')
            k0Edit.addItem('LA-LK. Machined parts')
            k0Edit.addItem('MA-MK. Nuts and bolts')
            k0Edit.addItem('NA-NK. Casting machining')
            k0Edit.addItem('OA-OK. Welding composite')
            k0Edit.addItem('PA-PK. Sheet metal assembled')
            k0Edit.addItem('RA-RK. Plastic parts')
            k0Edit.addItem('SA-SK. Prefab mounting parts')
            k0Edit.addItem('TA-TK. Assembled Parts')
            k0Edit.activated[str].connect(self.k0Changed)
           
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
            grid.addWidget(lbl , 1, 0, 1, 2)
                        
            grid.addWidget(k0Edit, 3, 0, 1, 3, Qt.AlignRight)
                        
            self.setLayout(grid)
            self.setGeometry(500, 300, 150, 150)
            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 6, 0, 1, 3)
            
            logo = QLabel()
            logger.debug("__init__(parent=%s): logo → %s", parent, logo, extra={"event.action": "__init__"})
            pixmap = QPixmap('./images/logos/logo.jpg')
            logo.setPixmap(pixmap)
            logger.debug("__init__(self=%s,parent=%s): logo → %s", self, parent, logo, extra={"event.action": "__init__"})
            grid.addWidget(logo , 1, 2, 1, 1, Qt.AlignRight)
   
            applyBtn = QPushButton('Clusters')
            logger.debug("__init__(parent=%s): applyBtn → %s", parent, applyBtn, extra={"event.action": "__init__"})
            applyBtn.clicked.connect(self.accept)
    
            grid.addWidget(applyBtn, 5, 2)
            applyBtn.setFont(QFont("Arial",10))
            applyBtn.setFixedWidth(100)
            applyBtn.setStyleSheet("color: black;  background-color: gainsboro")
            logger.debug("__init__(self=%s,parent=%s): applyBtn → %s", self, parent, applyBtn, extra={"event.action": "__init__"})
            
            cancelBtn = QPushButton('Close')
            logger.debug("__init__(parent=%s): cancelBtn → %s", parent, cancelBtn, extra={"event.action": "__init__"})
            cancelBtn.clicked.connect(lambda: windowSluit(self,m_email))
    
            grid.addWidget(cancelBtn, 5, 1, 1, 1,Qt.AlignRight)
            cancelBtn.setFont(QFont("Arial",10))
            cancelBtn.setFixedWidth(100)
            logger.debug("<<< Exiting __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            logger.debug("__init__(self=%s,parent=%s): cancelBtn → %s", self, parent, cancelBtn, extra={"event.action": "__init__"})
            cancelBtn.setStyleSheet("color: black;  background-color: gainsboro")
           
        def k0Changed(self, text):
            logger.warning(">>> Entering k0Changed(text=%s)", text, extra={"event.action": "k0Changed", "logrite.text": text})
            self.Keuze.setText(text)
            logger.debug("<<< Exiting k0Changed(text=%s)", text, extra={"event.action": "k0Changed", "logrite.text": text})
                    
        def returnk0(self):
            logger.warning(">>> Entering returnk0()", extra={"event.action": "returnk0"})
            logger.debug("<<< Exiting returnk0()", extra={"event.action": "returnk0"})
            return self.Keuze.text()
                   
        @staticmethod
        def getData(parent=None):
            logger.warning(">>> Entering getData(parent=%s)", parent, extra={"event.action": "getData"})
            dialog = Widget(parent)
            logger.debug("getData(parent=%s): dialog → %s", parent, dialog, extra={"event.action": "getData"})
            dialog.exec_()
            logger.debug("<<< Exiting getData(parent=%s)", parent, extra={"event.action": "getData"})
            return [dialog.returnk0()]       

    window = Widget()
    data = window.getData()
    keuze = ''
    if not data[0]:
        ongKeuze()
        zoeken(m_email)
    elif data[0][0] == '0':
        keuze = ''
    elif data[0]:
        keuze = data[0][0]
    toonIclusters(keuze, m_email)  
  
def toonIclusters(keuze, m_email) :            
    logger.warning(">>> Entering toonIclusters(keuze=%s,m_email=<redacted>)", keuze, extra={"event.action": "toonIclusters", "logrite.keuze": keuze})
    class MyWindow(QDialog):
        def __init__(self, data_list, header, *args):
            logger.warning(">>> Entering __init__(data_list=%s,header=%s)", data_list, header, extra={"event.action": "__init__", "logrite.data_list": data_list})
            QWidget.__init__(self, *args,)
            self.setGeometry(100, 50, 1800, 900)
            self.setWindowTitle('Cluster Calculation')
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
            table_view.clicked.connect(showSelection)
            grid.addWidget(table_view, 0, 0, 1, 16)
            
            lbl = QLabel()
            logger.debug("__init__(data_list=%s,header=%s): lbl → %s", data_list, header, lbl, extra={"event.action": "__init__", "logrite.data_list": data_list})
            logger.debug("__init__(self=%s,data_list=%s,header=%s): lbl → %s", self, data_list, header, lbl, extra={"event.action": "__init__", "logrite.data_list": data_list})
            pixmap = QPixmap('./images/logos/verbinding.jpg')
            logger.debug("__init__(data_list=%s,header=%s): pixmap → %s", data_list, header, pixmap, extra={"event.action": "__init__", "logrite.data_list": data_list})
            lbl.setPixmap(pixmap)
            grid.addWidget(lbl, 1, 0, 1, 2)
       
            logo = QLabel()
            logger.debug("__init__(data_list=%s,header=%s): logo → %s", data_list, header, logo, extra={"event.action": "__init__", "logrite.data_list": data_list})
            pixmap = QPixmap('./images/logos/logo.jpg')
            logo.setPixmap(pixmap)
            logger.debug("__init__(self=%s,data_list=%s,header=%s): logo → %s", self, data_list, header, logo, extra={"event.action": "__init__", "logrite.data_list": data_list})
            grid.addWidget(logo , 1, 15, 1, 1, Qt.AlignRight)
            
            freshBtn = QPushButton('Refresh')
            logger.debug("__init__(data_list=%s,header=%s): freshBtn → %s", data_list, header, freshBtn, extra={"event.action": "__init__", "logrite.data_list": data_list})
            freshBtn.clicked.connect(lambda: refresh(keuze, m_email, self))

            freshBtn.setFont(QFont("Arial",10))
            freshBtn.setFixedWidth(100) 
            freshBtn.setStyleSheet("color: black;  background-color: gainsboro")
            logger.debug("__init__(self=%s,data_list=%s,header=%s): freshBtn → %s", self, data_list, header, freshBtn, extra={"event.action": "__init__", "logrite.data_list": data_list})
   
            grid.addWidget(freshBtn, 1, 14, 1, 1, Qt.AlignRight)
        
            sluitBtn = QPushButton('Close')
            logger.debug("__init__(data_list=%s,header=%s): sluitBtn → %s", data_list, header, sluitBtn, extra={"event.action": "__init__", "logrite.data_list": data_list})
            sluitBtn.clicked.connect(self.close)

            sluitBtn.setFont(QFont("Arial",10))
            sluitBtn.setFixedWidth(100) 
            sluitBtn.setStyleSheet("color: black;  background-color: gainsboro") 
            logger.debug("__init__(self=%s,data_list=%s,header=%s): sluitBtn → %s", self, data_list, header, sluitBtn, extra={"event.action": "__init__", "logrite.data_list": data_list})
            
            grid.addWidget(sluitBtn, 1, 13, 1, 1, Qt.AlignRight)
            
            grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 1, 0, 1, 16, Qt.AlignCenter)
            
            self.setLayout(grid)
            self.setGeometry(50, 50, 1800, 900)
            self.setLayout(grid)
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
             
    header = ['Cluster number','Description','Price','Unit','Materials','Wages',\
              'Services','Equipment','Hiring','Set costs\nsawing','Sawing','Set costs\nplaning','Planing',\
              'Set costs\nstabbing','Stabbing','Set costs\ndrilling','Drilling','Set costs\nmilling','Milling','Set costs\nturning small',\
              'Turning small','Set costs\nturning big','Turning big','Set costs\nthreading','Threading',\
              'Set costs\nCNC turning','CNC turning','Set costs\nCNC milling','CNC milling',\
              'Set costs\ncutting','Cutting','Set costs\nfolding','Folding','Set costs\npunching','Punching',\
              'Set costs\nwelding co2','Welding co2','Set costs\nwelding hand','Welding hand','Set costs\npacking',\
              'Packing','Set costs\ngalvanise','Galvanise','Set costs\nmuffling','Muffling','Set costs\npainting',\
              'Painting','Set costs\nspraying','Spraying','Set costs\nstamping','Stamping','Set costs\npressing',\
              'Pressing','Set costs\ngrit blasting','Grit blasting','Set costs\nmounting','Mounting']
    
    metadata = MetaData()
    iclusters = Table('iclusters', metadata,
        Column('iclusterID', String, primary_key=True),
        Column('omschrijving', String),
        Column('prijs', Float),
        Column('eenheid', String),
        Column('materialen', Float),
        Column('lonen', Float),
        Column('diensten', Float),
        Column('materieel', Float),
        Column('inhuur', Float),
        Column('szagen', Float),
        Column('zagen', Float),
        Column('sschaven', Float),
        Column('schaven', Float),
        Column('ssteken', Float),
        Column('steken', Float),
        Column('sboren', Float),
        Column('boren', Float),
        Column('sfrezen', Float),
        Column('frezen', Float),
        Column('sdraaien_klein', Float),
        Column('draaien_klein', Float),
        Column('sdraaien_groot', Float),
        Column('draaien_groot', Float),
        Column('stappen', Float),
        Column('tappen', Float),
        Column('snube_draaien', Float),
        Column('nube_draaien', Float),
        Column('snube_bewerken', Float),
        Column('nube_bewerken', Float),
        Column('sknippen', Float),
        Column('knippen', Float),
        Column('skanten', Float),
        Column('kanten', Float),
        Column('sstansen', Float),
        Column('stansen', Float),
        Column('slassen_co2', Float),
        Column('lassen_co2', Float),
        Column('slassen_hand', Float),
        Column('lassen_hand', Float),
        Column('sverpakken', Float),
        Column('verpakken', Float),
        Column('sverzinken', Float),
        Column('verzinken', Float),
        Column('smoffelen', Float),
        Column('moffelen', Float),
        Column('sschilderen', Float),
        Column('schilderen', Float),
        Column('sspuiten', Float),
        Column('spuiten', Float),
        Column('sponsen', Float),
        Column('ponsen', Float),
        Column('spersen', Float),
        Column('persen', Float),
        Column('sgritstralen', Float),
        Column('gritstralen', Float),
        Column('smontage', Float),
        Column('montage', Float))
         
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    con = engine.connect()
    
    sel = select([iclusters]).where(iclusters.c.iclusterID.ilike(keuze+'%'))\
                          .order_by(iclusters.c.iclusterID)

    if con.execute(sel).fetchone():
        rp = con.execute(sel)
    else:
        geenRecord()
        zoeken(m_email)
        
    data_list=[]
    for row in rp:
        data_list += [(row)]
        
    def showSelection(idx):
        logger.warning(">>> Entering showSelection(idx=%s)", idx, extra={"event.action": "showSelection", "logrite.idx": idx})
        clusternr = idx.data()
        logger.debug("showSelection(idx=%s): clusternr → %s", idx, clusternr, extra={"event.action": "showSelection", "logrite.idx": idx})
        if idx.column() == 0:
            engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
            logger.debug("showSelection(idx=%s): engine → %s", idx, engine, extra={"event.action": "showSelection", "logrite.idx": idx})
            con = engine.connect()
            logger.debug("showSelection(idx=%s): con → %s", idx, con, extra={"event.action": "showSelection", "logrite.idx": idx})
            selcl = select([iclusters]).where(iclusters.c.iclusterID == clusternr)
            logger.debug("showSelection(idx=%s): selcl → %s", idx, selcl, extra={"event.action": "showSelection", "logrite.idx": idx})
            rpsel = con.execute(selcl).first()
            logger.debug("showSelection(idx=%s): rpsel → %s", idx, rpsel, extra={"event.action": "showSelection", "logrite.idx": idx})
            
            class MainWindow(QDialog):
                logger.debug("<<< Exiting showSelection(idx=%s)", idx, extra={"event.action": "showSelection", "logrite.idx": idx})
                def __init__(self):
                    logger.warning(">>> Entering __init__()", extra={"event.action": "__init__"})
                    QDialog.__init__(self)
                    
                    grid = QGridLayout()
                    logger.debug("__init__(): grid → %s", grid, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): grid → %s", self, grid, extra={"event.action": "__init__"})
                    grid.setSpacing(20)
                    self.setWindowTitle("Modify cluster")
                    self.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
                    
                    self.setFont(QFont('Arial', 10))   
                    
                    self.Omschrijving = QLabel()
                    logger.debug("__init__(): self.Omschrijving → %s", self.Omschrijving, extra={"event.action": "__init__"})
                    q1Edit = QLineEdit(rpsel[1])
                    logger.debug("__init__(): q1Edit → %s", q1Edit, extra={"event.action": "__init__"})
                    q1Edit.setFixedWidth(400)
                    q1Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q1Edit → %s", self, q1Edit, extra={"event.action": "__init__"})
                    q1Edit.textChanged.connect(self.q1Changed) 
                    reg_ex = QRegExp("^.{0,49}$")
                    logger.debug("__init__(): reg_ex → %s", reg_ex, extra={"event.action": "__init__"})
                    input_validator = QRegExpValidator(reg_ex, q1Edit)
                    logger.debug("__init__(): input_validator → %s", input_validator, extra={"event.action": "__init__"})
                    q1Edit.setValidator(input_validator)
                                    
                    self.Prijs = QLabel()
                    logger.debug("__init__(): self.Prijs → %s", self.Prijs, extra={"event.action": "__init__"})
                    q2Edit = QLineEdit(str(round(float(rpsel[2]),2)))
                    logger.debug("__init__(): q2Edit → %s", q2Edit, extra={"event.action": "__init__"})
                    q2Edit.setFixedWidth(150)
                    q2Edit.setFont(QFont("Arial",10))
                    q2Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q2Edit → %s", self, q2Edit, extra={"event.action": "__init__"})
                    q2Edit.textChanged.connect(self.q2Changed) 
                    reg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q2Edit)
                    q2Edit.setValidator(input_validator)
                     
                    self.Eenheid = QLabel()
                    logger.debug("__init__(): self.Eenheid → %s", self.Eenheid, extra={"event.action": "__init__"})
                    q3Edit = QLineEdit(str(rpsel[3]))
                    logger.debug("__init__(): q3Edit → %s", q3Edit, extra={"event.action": "__init__"})
                    q3Edit.setFixedWidth(150)
                    q3Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q3Edit → %s", self, q3Edit, extra={"event.action": "__init__"})
                    q3Edit.textChanged.connect(self.q3Changed) 
                    reg_ex = QRegExp("^.{0,10}$")
                    input_validator = QRegExpValidator(reg_ex, q3Edit)
                    q3Edit.setValidator(input_validator)
                    
                    self.Materialen = QLabel()
                    logger.debug("__init__(): self.Materialen → %s", self.Materialen, extra={"event.action": "__init__"})
                    q4Edit = QLineEdit(str(round(float(rpsel[4]),2)))
                    logger.debug("__init__(): q4Edit → %s", q4Edit, extra={"event.action": "__init__"})
                    q4Edit.setFixedWidth(150)
                    q4Edit.setStyleSheet("QLineEdit { font-size: 10pt; font-family: Arial; color: black }")
                    q4Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q4Edit → %s", self, q4Edit, extra={"event.action": "__init__"})
                    q4Edit.textChanged.connect(self.q4Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    logger.debug("__init__(): rreg_ex → %s", rreg_ex, extra={"event.action": "__init__"})
                    input_validator = QRegExpValidator(reg_ex, q4Edit)
                    q4Edit.setValidator(input_validator)
                    q4Edit.setDisabled(True)
                    
                    self.Lonen = QLabel()
                    logger.debug("__init__(): self.Lonen → %s", self.Lonen, extra={"event.action": "__init__"})
                    q5Edit = QLineEdit(str(round(float(rpsel[5]),2)))
                    logger.debug("__init__(): q5Edit → %s", q5Edit, extra={"event.action": "__init__"})
                    q5Edit.setFixedWidth(150)
                    q5Edit.setStyleSheet("QLineEdit { font-size: 10pt; font-family: Arial; color: black }")
                    q5Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q5Edit → %s", self, q5Edit, extra={"event.action": "__init__"})
                    q5Edit.textChanged.connect(self.q5Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q5Edit)
                    q5Edit.setValidator(input_validator)
                    q5Edit.setDisabled(True)
                    
                    self.Diensten = QLabel()
                    logger.debug("__init__(): self.Diensten → %s", self.Diensten, extra={"event.action": "__init__"})
                    q6Edit = QLineEdit(str(round(float(rpsel[6]),2)))
                    logger.debug("__init__(): q6Edit → %s", q6Edit, extra={"event.action": "__init__"})
                    q6Edit.setFixedWidth(150)
                    q6Edit.setStyleSheet("QLineEdit { font-size: 10pt; font-family: Arial; color: black }")
                    q6Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q6Edit → %s", self, q6Edit, extra={"event.action": "__init__"})
                    q6Edit.textChanged.connect(self.q6Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q6Edit)
                    q6Edit.setValidator(input_validator)
                    q6Edit.setDisabled(True)
                    
                    self.Materiëel = QLabel()
                    q7Edit = QLineEdit(str(round(float(rpsel[7]),2)))
                    logger.debug("__init__(): q7Edit → %s", q7Edit, extra={"event.action": "__init__"})
                    q7Edit.setFixedWidth(150)
                    q7Edit.setStyleSheet("QLineEdit { font-size: 10pt; font-family: Arial; color: black }")
                    q7Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q7Edit → %s", self, q7Edit, extra={"event.action": "__init__"})
                    q7Edit.textChanged.connect(self.q7Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q7Edit)
                    q7Edit.setValidator(input_validator)
                    q7Edit.setDisabled(True)
                    
                    self.Inhuur = QLabel()
                    logger.debug("__init__(): self.Inhuur → %s", self.Inhuur, extra={"event.action": "__init__"})
                    q8Edit = QLineEdit(str(round(float(rpsel[8]),2)))
                    logger.debug("__init__(): q8Edit → %s", q8Edit, extra={"event.action": "__init__"})
                    q8Edit.setFixedWidth(150)
                    q8Edit.setStyleSheet("QLineEdit { font-size: 10pt; font-family: Arial; color: black }")
                    q8Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q8Edit → %s", self, q8Edit, extra={"event.action": "__init__"})
                    q8Edit.textChanged.connect(self.q8Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q8Edit)
                    q8Edit.setValidator(input_validator)
                    q8Edit.setDisabled(True)
                      
                    self.Szagen = QLabel()
                    logger.debug("__init__(): self.Szagen → %s", self.Szagen, extra={"event.action": "__init__"})
                    q9Edit = QLineEdit(str(round(float(rpsel[9]),2)))
                    logger.debug("__init__(): q9Edit → %s", q9Edit, extra={"event.action": "__init__"})
                    q9Edit.setFixedWidth(150)
                    q9Edit.setAlignment(Qt.AlignRight)
                    q9Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q9Edit → %s", self, q9Edit, extra={"event.action": "__init__"})
                    q9Edit.textChanged.connect(self.q9Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q9Edit)
                    q9Edit.setValidator(input_validator)
                    
                    self.Zagen = QLabel()
                    logger.debug("__init__(): self.Zagen → %s", self.Zagen, extra={"event.action": "__init__"})
                    q10Edit = QLineEdit(str(round(float(rpsel[10]),2)))
                    logger.debug("__init__(): q10Edit → %s", q10Edit, extra={"event.action": "__init__"})
                    q10Edit.setFixedWidth(150)
                    q10Edit.setAlignment(Qt.AlignRight)
                    q10Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q10Edit → %s", self, q10Edit, extra={"event.action": "__init__"})
                    q10Edit.textChanged.connect(self.q10Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q10Edit)
                    q10Edit.setValidator(input_validator)
                    
                    self.Sschaven = QLabel()
                    logger.debug("__init__(): self.Sschaven → %s", self.Sschaven, extra={"event.action": "__init__"})
                    q11Edit = QLineEdit(str(round(float(rpsel[11]),2)))
                    logger.debug("__init__(): q11Edit → %s", q11Edit, extra={"event.action": "__init__"})
                    q11Edit.setFixedWidth(150)
                    q11Edit.setFont(QFont("Arial",10))
                    q11Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q11Edit → %s", self, q11Edit, extra={"event.action": "__init__"})
                    q11Edit.textChanged.connect(self.q11Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q11Edit)
                    q11Edit.setValidator(input_validator)
                    
                    self.Schaven = QLabel()
                    logger.debug("__init__(): self.Schaven → %s", self.Schaven, extra={"event.action": "__init__"})
                    q12Edit = QLineEdit(str(round(float(rpsel[12]),2)))
                    logger.debug("__init__(): q12Edit → %s", q12Edit, extra={"event.action": "__init__"})
                    q12Edit.setFixedWidth(150)
                    q12Edit.setAlignment(Qt.AlignRight)
                    q12Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q12Edit → %s", self, q12Edit, extra={"event.action": "__init__"})
                    q12Edit.textChanged.connect(self.q12Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q12Edit)
                    q12Edit.setValidator(input_validator)
                    
                    self.Ssteken = QLabel()
                    logger.debug("__init__(): self.Ssteken → %s", self.Ssteken, extra={"event.action": "__init__"})
                    q13Edit = QLineEdit(str(round(float(rpsel[13]),2)))
                    logger.debug("__init__(): q13Edit → %s", q13Edit, extra={"event.action": "__init__"})
                    q13Edit.setFixedWidth(150)
                    q13Edit.setAlignment(Qt.AlignRight)
                    q13Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q13Edit → %s", self, q13Edit, extra={"event.action": "__init__"})
                    q13Edit.textChanged.connect(self.q13Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q13Edit)
                    q13Edit.setValidator(input_validator)
                    
                    self.Steken = QLabel()
                    logger.debug("__init__(): self.Steken → %s", self.Steken, extra={"event.action": "__init__"})
                    q14Edit = QLineEdit(str(round(float(rpsel[14]),2)))
                    logger.debug("__init__(): q14Edit → %s", q14Edit, extra={"event.action": "__init__"})
                    q14Edit.setFixedWidth(150)
                    q14Edit.setFont(QFont("Arial",10))
                    q14Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q14Edit → %s", self, q14Edit, extra={"event.action": "__init__"})
                    q14Edit.textChanged.connect(self.q14Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q14Edit)
                    q14Edit.setValidator(input_validator)
                    
                    self.Sboren = QLabel()
                    logger.debug("__init__(): self.Sboren → %s", self.Sboren, extra={"event.action": "__init__"})
                    q15Edit = QLineEdit(str(round(float(rpsel[15]),2)))
                    logger.debug("__init__(): q15Edit → %s", q15Edit, extra={"event.action": "__init__"})
                    q15Edit.setFixedWidth(150)
                    q15Edit.setAlignment(Qt.AlignRight)
                    q15Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q15Edit → %s", self, q15Edit, extra={"event.action": "__init__"})
                    q15Edit.textChanged.connect(self.q15Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q15Edit)
                    q15Edit.setValidator(input_validator)
                                   
                    self.Boren = QLabel()
                    logger.debug("__init__(): self.Boren → %s", self.Boren, extra={"event.action": "__init__"})
                    q16Edit = QLineEdit(str(round(float(rpsel[16]),2)))
                    logger.debug("__init__(): q16Edit → %s", q16Edit, extra={"event.action": "__init__"})
                    q16Edit.setFixedWidth(150)
                    q16Edit.setAlignment(Qt.AlignRight)
                    q16Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q16Edit → %s", self, q16Edit, extra={"event.action": "__init__"})
                    q16Edit.textChanged.connect(self.q16Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q16Edit)
                    q16Edit.setValidator(input_validator)
                    
                    self.Sfrezen = QLabel()
                    logger.debug("__init__(): self.Sfrezen → %s", self.Sfrezen, extra={"event.action": "__init__"})
                    q17Edit = QLineEdit(str(round(float(rpsel[17]),2)))
                    logger.debug("__init__(): q17Edit → %s", q17Edit, extra={"event.action": "__init__"})
                    q17Edit.setFixedWidth(150)
                    q17Edit.setAlignment(Qt.AlignRight)
                    q17Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q17Edit → %s", self, q17Edit, extra={"event.action": "__init__"})
                    q17Edit.textChanged.connect(self.q17Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q17Edit)
                    q17Edit.setValidator(input_validator)
                    
                    self.Frezen = QLabel()
                    logger.debug("__init__(): self.Frezen → %s", self.Frezen, extra={"event.action": "__init__"})
                    q18Edit = QLineEdit(str(round(float(rpsel[18]),2)))
                    logger.debug("__init__(): q18Edit → %s", q18Edit, extra={"event.action": "__init__"})
                    q18Edit.setFixedWidth(150)
                    q18Edit.setAlignment(Qt.AlignRight)
                    q18Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q18Edit → %s", self, q18Edit, extra={"event.action": "__init__"})
                    q18Edit.textChanged.connect(self.q18Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q18Edit)
                    q18Edit.setValidator(input_validator)  
                    
                    self.Sdraaien_klein = QLabel()
                    logger.debug("__init__(): self.Sdraaien_klein → %s", self.Sdraaien_klein, extra={"event.action": "__init__"})
                    q19Edit = QLineEdit(str(round(float(rpsel[19]),2)))
                    logger.debug("__init__(): q19Edit → %s", q19Edit, extra={"event.action": "__init__"})
                    q19Edit.setFixedWidth(150)
                    q19Edit.setAlignment(Qt.AlignRight)
                    q19Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q19Edit → %s", self, q19Edit, extra={"event.action": "__init__"})
                    q19Edit.textChanged.connect(self.q19Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q19Edit)
                    q19Edit.setValidator(input_validator)
                         
                    self.Draaien_klein = QLabel()
                    logger.debug("__init__(): self.Draaien_klein → %s", self.Draaien_klein, extra={"event.action": "__init__"})
                    q20Edit = QLineEdit(str(round(float(rpsel[20]),2)))
                    logger.debug("__init__(): q20Edit → %s", q20Edit, extra={"event.action": "__init__"})
                    q20Edit.setFixedWidth(150)
                    q20Edit.setAlignment(Qt.AlignRight)
                    q20Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q20Edit → %s", self, q20Edit, extra={"event.action": "__init__"})
                    q20Edit.textChanged.connect(self.q20Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q20Edit)
                    q20Edit.setValidator(input_validator)
                    
                    self.Sdraaien_groot = QLabel()
                    logger.debug("__init__(): self.Sdraaien_groot → %s", self.Sdraaien_groot, extra={"event.action": "__init__"})
                    q21Edit = QLineEdit(str(round(float(rpsel[21]),2)))
                    logger.debug("__init__(): q21Edit → %s", q21Edit, extra={"event.action": "__init__"})
                    q21Edit.setFixedWidth(150)
                    q21Edit.setAlignment(Qt.AlignRight)
                    q21Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q21Edit → %s", self, q21Edit, extra={"event.action": "__init__"})
                    q21Edit.textChanged.connect(self.q21Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q21Edit)
                    q21Edit.setValidator(input_validator)
                    
                    self.Draaien_groot = QLabel()
                    logger.debug("__init__(): self.Draaien_groot → %s", self.Draaien_groot, extra={"event.action": "__init__"})
                    q22Edit = QLineEdit(str(round(float(rpsel[22]),2)))
                    logger.debug("__init__(): q22Edit → %s", q22Edit, extra={"event.action": "__init__"})
                    q22Edit.setFixedWidth(150)
                    q22Edit.setAlignment(Qt.AlignRight)
                    q22Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q22Edit → %s", self, q22Edit, extra={"event.action": "__init__"})
                    q22Edit.textChanged.connect(self.q22Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q22Edit)
                    q22Edit.setValidator(input_validator)
                    
                    self.Stappen = QLabel()
                    logger.debug("__init__(): self.Stappen → %s", self.Stappen, extra={"event.action": "__init__"})
                    q23Edit = QLineEdit(str(round(float(rpsel[23]),2)))
                    logger.debug("__init__(): q23Edit → %s", q23Edit, extra={"event.action": "__init__"})
                    q23Edit.setFixedWidth(150)
                    q23Edit.setAlignment(Qt.AlignRight)
                    q23Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q23Edit → %s", self, q23Edit, extra={"event.action": "__init__"})
                    q23Edit.textChanged.connect(self.q23Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q23Edit)
                    q23Edit.setValidator(input_validator)
                       
                    self.Tappen = QLabel()
                    logger.debug("__init__(): self.Tappen → %s", self.Tappen, extra={"event.action": "__init__"})
                    q24Edit = QLineEdit(str(round(float(rpsel[24]),2)))
                    logger.debug("__init__(): q24Edit → %s", q24Edit, extra={"event.action": "__init__"})
                    q24Edit.setFixedWidth(150)
                    q24Edit.setAlignment(Qt.AlignRight)
                    q24Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q24Edit → %s", self, q24Edit, extra={"event.action": "__init__"})
                    q24Edit.textChanged.connect(self.q24Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q24Edit)
                    q24Edit.setValidator(input_validator)
                    
                    self.Snube_draaien = QLabel()
                    logger.debug("__init__(): self.Snube_draaien → %s", self.Snube_draaien, extra={"event.action": "__init__"})
                    q25Edit = QLineEdit(str(round(float(rpsel[25]),2)))
                    logger.debug("__init__(): q25Edit → %s", q25Edit, extra={"event.action": "__init__"})
                    q25Edit.setFixedWidth(150)
                    q25Edit.setAlignment(Qt.AlignRight)
                    q25Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q25Edit → %s", self, q25Edit, extra={"event.action": "__init__"})
                    q25Edit.textChanged.connect(self.q25Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q25Edit)
                    q25Edit.setValidator(input_validator)
                    
                    self.Nube_draaien = QLabel()
                    logger.debug("__init__(): self.Nube_draaien → %s", self.Nube_draaien, extra={"event.action": "__init__"})
                    q26Edit = QLineEdit(str(round(float(rpsel[26]),2)))
                    logger.debug("__init__(): q26Edit → %s", q26Edit, extra={"event.action": "__init__"})
                    q26Edit.setFixedWidth(150)
                    q26Edit.setAlignment(Qt.AlignRight)
                    q26Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q26Edit → %s", self, q26Edit, extra={"event.action": "__init__"})
                    q26Edit.textChanged.connect(self.q26Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q26Edit)
                    q26Edit.setValidator(input_validator)
                    
                    self.Snube_bewerken = QLabel()
                    logger.debug("__init__(): self.Snube_bewerken → %s", self.Snube_bewerken, extra={"event.action": "__init__"})
                    q27Edit = QLineEdit(str(round(float(rpsel[27]),2)))
                    logger.debug("__init__(): q27Edit → %s", q27Edit, extra={"event.action": "__init__"})
                    q27Edit.setFixedWidth(150)
                    q27Edit.setAlignment(Qt.AlignRight)
                    q27Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q27Edit → %s", self, q27Edit, extra={"event.action": "__init__"})
                    q27Edit.textChanged.connect(self.q27Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q27Edit)
                    q27Edit.setValidator(input_validator)
                    
                    self.Nube_bewerken = QLabel()
                    logger.debug("__init__(): self.Nube_bewerken → %s", self.Nube_bewerken, extra={"event.action": "__init__"})
                    q28Edit = QLineEdit(str(round(float(rpsel[28]),2)))
                    logger.debug("__init__(): q28Edit → %s", q28Edit, extra={"event.action": "__init__"})
                    q28Edit.setFixedWidth(150)
                    q28Edit.setAlignment(Qt.AlignRight)
                    q28Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q28Edit → %s", self, q28Edit, extra={"event.action": "__init__"})
                    q28Edit.textChanged.connect(self.q28Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q28Edit)
                    q28Edit.setValidator(input_validator)
                    
                    self.Sknippen = QLabel()
                    logger.debug("__init__(): self.Sknippen → %s", self.Sknippen, extra={"event.action": "__init__"})
                    q29Edit = QLineEdit(str(round(float(rpsel[29]),2)))
                    logger.debug("__init__(): q29Edit → %s", q29Edit, extra={"event.action": "__init__"})
                    q29Edit.setFixedWidth(150)
                    q29Edit.setAlignment(Qt.AlignRight)
                    q29Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q29Edit → %s", self, q29Edit, extra={"event.action": "__init__"})
                    q29Edit.textChanged.connect(self.q29Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q29Edit)
                    q29Edit.setValidator(input_validator)
                       
                    self.Knippen = QLabel()
                    logger.debug("__init__(): self.Knippen → %s", self.Knippen, extra={"event.action": "__init__"})
                    q30Edit = QLineEdit(str(round(float(rpsel[30]),2)))
                    logger.debug("__init__(): q30Edit → %s", q30Edit, extra={"event.action": "__init__"})
                    q30Edit.setFixedWidth(150)
                    q30Edit.setAlignment(Qt.AlignRight)
                    q30Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q30Edit → %s", self, q30Edit, extra={"event.action": "__init__"})
                    q30Edit.textChanged.connect(self.q30Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q30Edit)
                    q30Edit.setValidator(input_validator)
                    
                    self.Skanten = QLabel()
                    logger.debug("__init__(): self.Skanten → %s", self.Skanten, extra={"event.action": "__init__"})
                    q31Edit = QLineEdit(str(round(float(rpsel[31]),2)))
                    logger.debug("__init__(): q31Edit → %s", q31Edit, extra={"event.action": "__init__"})
                    q31Edit.setFixedWidth(150)
                    q31Edit.setAlignment(Qt.AlignRight)
                    q31Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q31Edit → %s", self, q31Edit, extra={"event.action": "__init__"})
                    q31Edit.textChanged.connect(self.q31Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q31Edit)
                    q31Edit.setValidator(input_validator)
                            
                    self.Kanten = QLabel()
                    logger.debug("__init__(): self.Kanten → %s", self.Kanten, extra={"event.action": "__init__"})
                    q32Edit = QLineEdit(str(round(float(rpsel[32]),2)))
                    logger.debug("__init__(): q32Edit → %s", q32Edit, extra={"event.action": "__init__"})
                    q32Edit.setFixedWidth(150)
                    q32Edit.setAlignment(Qt.AlignRight)
                    q32Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q32Edit → %s", self, q32Edit, extra={"event.action": "__init__"})
                    q32Edit.textChanged.connect(self.q32Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q32Edit)
                    q32Edit.setValidator(input_validator)
                    
                    self.Sstansen = QLabel()
                    logger.debug("__init__(): self.Sstansen → %s", self.Sstansen, extra={"event.action": "__init__"})
                    q33Edit = QLineEdit(str(round(float(rpsel[33]),2)))
                    logger.debug("__init__(): q33Edit → %s", q33Edit, extra={"event.action": "__init__"})
                    q33Edit.setFixedWidth(150)
                    q33Edit.setAlignment(Qt.AlignRight)
                    q33Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q33Edit → %s", self, q33Edit, extra={"event.action": "__init__"})
                    q33Edit.textChanged.connect(self.q33Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q33Edit)
                    q33Edit.setValidator(input_validator)
                    
                    self.Stansen = QLabel()
                    logger.debug("__init__(): self.Stansen → %s", self.Stansen, extra={"event.action": "__init__"})
                    q34Edit = QLineEdit(str(round(float(rpsel[34]),2)))
                    logger.debug("__init__(): q34Edit → %s", q34Edit, extra={"event.action": "__init__"})
                    q34Edit.setFixedWidth(150)
                    q34Edit.setAlignment(Qt.AlignRight)
                    q34Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q34Edit → %s", self, q34Edit, extra={"event.action": "__init__"})
                    q34Edit.textChanged.connect(self.q34Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q34Edit)
                    q34Edit.setValidator(input_validator)
                    
                    self.Slassen_CO2 = QLabel()
                    logger.debug("__init__(): self.Slassen_CO2 → %s", self.Slassen_CO2, extra={"event.action": "__init__"})
                    q35Edit = QLineEdit(str(round(float(rpsel[35]),2)))
                    logger.debug("__init__(): q35Edit → %s", q35Edit, extra={"event.action": "__init__"})
                    q35Edit.setFixedWidth(150)
                    q35Edit.setAlignment(Qt.AlignRight)
                    q35Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q35Edit → %s", self, q35Edit, extra={"event.action": "__init__"})
                    q35Edit.textChanged.connect(self.q35Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q35Edit)
                    q35Edit.setValidator(input_validator)
                    
                    self.Lassen_CO2 = QLabel()
                    logger.debug("__init__(): self.Lassen_CO2 → %s", self.Lassen_CO2, extra={"event.action": "__init__"})
                    q36Edit = QLineEdit(str(round(float(rpsel[36]),2)))
                    logger.debug("__init__(): q36Edit → %s", q36Edit, extra={"event.action": "__init__"})
                    q36Edit.setFixedWidth(150)
                    q36Edit.setAlignment(Qt.AlignRight)
                    q36Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q36Edit → %s", self, q36Edit, extra={"event.action": "__init__"})
                    q36Edit.textChanged.connect(self.q36Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q36Edit)
                    q36Edit.setValidator(input_validator)
                    
                    self.Slassen_hand = QLabel()
                    logger.debug("__init__(): self.Slassen_hand → %s", self.Slassen_hand, extra={"event.action": "__init__"})
                    q37Edit = QLineEdit(str(round(float(rpsel[37]),2)))
                    logger.debug("__init__(): q37Edit → %s", q37Edit, extra={"event.action": "__init__"})
                    q37Edit.setFixedWidth(150)
                    q37Edit.setAlignment(Qt.AlignRight)
                    q37Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q37Edit → %s", self, q37Edit, extra={"event.action": "__init__"})
                    q37Edit.textChanged.connect(self.q37Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q37Edit)
                    q37Edit.setValidator(input_validator)
                    
                    self.Lassen_hand = QLabel()
                    logger.debug("__init__(): self.Lassen_hand → %s", self.Lassen_hand, extra={"event.action": "__init__"})
                    q38Edit = QLineEdit(str(round(float(rpsel[38]),2)))
                    logger.debug("__init__(): q38Edit → %s", q38Edit, extra={"event.action": "__init__"})
                    q38Edit.setFixedWidth(150)
                    q38Edit.setAlignment(Qt.AlignRight)
                    q38Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q38Edit → %s", self, q38Edit, extra={"event.action": "__init__"})
                    q38Edit.textChanged.connect(self.q38Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q38Edit)
                    q38Edit.setValidator(input_validator)
                    
                    self.Sverpakken = QLabel()
                    logger.debug("__init__(): self.Sverpakken → %s", self.Sverpakken, extra={"event.action": "__init__"})
                    q39Edit = QLineEdit(str(round(float(rpsel[39]),2)))
                    logger.debug("__init__(): q39Edit → %s", q39Edit, extra={"event.action": "__init__"})
                    q39Edit.setFixedWidth(150)
                    q39Edit.setFont(QFont("Arial",10))
                    q39Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q39Edit → %s", self, q39Edit, extra={"event.action": "__init__"})
                    q39Edit.textChanged.connect(self.q39Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q39Edit)
                    q39Edit.setValidator(input_validator)
                    
                    self.Verpakken = QLabel()
                    logger.debug("__init__(): self.Verpakken → %s", self.Verpakken, extra={"event.action": "__init__"})
                    q40Edit = QLineEdit(str(round(float(rpsel[40]),2)))
                    logger.debug("__init__(): q40Edit → %s", q40Edit, extra={"event.action": "__init__"})
                    q40Edit.setFixedWidth(150)
                    q40Edit.setFont(QFont("Arial",10))
                    q40Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q40Edit → %s", self, q40Edit, extra={"event.action": "__init__"})
                    q40Edit.textChanged.connect(self.q40Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q40Edit)
                    q40Edit.setValidator(input_validator)
                    
                    self.Sverzinken = QLabel()
                    logger.debug("__init__(): self.Sverzinken → %s", self.Sverzinken, extra={"event.action": "__init__"})
                    q41Edit = QLineEdit(str(round(float(rpsel[41]),2)))
                    logger.debug("__init__(): q41Edit → %s", q41Edit, extra={"event.action": "__init__"})
                    q41Edit.setFixedWidth(150)
                    q41Edit.setFont(QFont("Arial",10))
                    q41Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q41Edit → %s", self, q41Edit, extra={"event.action": "__init__"})
                    q41Edit.textChanged.connect(self.q41Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q41Edit)
                    q41Edit.setValidator(input_validator)
                    
                    self.Verzinken = QLabel()
                    logger.debug("__init__(): self.Verzinken → %s", self.Verzinken, extra={"event.action": "__init__"})
                    q42Edit = QLineEdit(str(round(float(rpsel[42]),2)))
                    logger.debug("__init__(): q42Edit → %s", q42Edit, extra={"event.action": "__init__"})
                    q42Edit.setFixedWidth(150)
                    q42Edit.setAlignment(Qt.AlignRight)
                    q42Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q42Edit → %s", self, q42Edit, extra={"event.action": "__init__"})
                    q42Edit.textChanged.connect(self.q42Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q42Edit)
                    q42Edit.setValidator(input_validator)
                    
                    self.Smoffelen = QLabel()
                    logger.debug("__init__(): self.Smoffelen → %s", self.Smoffelen, extra={"event.action": "__init__"})
                    q43Edit = QLineEdit(str(round(float(rpsel[43]),2)))
                    logger.debug("__init__(): q43Edit → %s", q43Edit, extra={"event.action": "__init__"})
                    q43Edit.setFixedWidth(150)
                    q43Edit.setAlignment(Qt.AlignRight)
                    q43Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q43Edit → %s", self, q43Edit, extra={"event.action": "__init__"})
                    q43Edit.textChanged.connect(self.q43Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q43Edit)
                    q43Edit.setValidator(input_validator)
                    
                    self.Moffelen = QLabel()
                    logger.debug("__init__(): self.Moffelen → %s", self.Moffelen, extra={"event.action": "__init__"})
                    q44Edit = QLineEdit(str(round(float(rpsel[44]),2)))
                    logger.debug("__init__(): q44Edit → %s", q44Edit, extra={"event.action": "__init__"})
                    q44Edit.setFixedWidth(150)
                    q44Edit.setAlignment(Qt.AlignRight)
                    q44Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q44Edit → %s", self, q44Edit, extra={"event.action": "__init__"})
                    q44Edit.textChanged.connect(self.q44Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q44Edit)
                    q44Edit.setValidator(input_validator)
                    
                    self.Sschilderen = QLabel()
                    logger.debug("__init__(): self.Sschilderen → %s", self.Sschilderen, extra={"event.action": "__init__"})
                    q45Edit = QLineEdit(str(round(float(rpsel[45]),2)))
                    logger.debug("__init__(): q45Edit → %s", q45Edit, extra={"event.action": "__init__"})
                    q45Edit.setFixedWidth(150)
                    q45Edit.setAlignment(Qt.AlignRight)
                    q45Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q45Edit → %s", self, q45Edit, extra={"event.action": "__init__"})
                    q45Edit.textChanged.connect(self.q45Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q45Edit)
                    q45Edit.setValidator(input_validator)
        
                    self.Schilderen = QLabel()
                    logger.debug("__init__(): self.Schilderen → %s", self.Schilderen, extra={"event.action": "__init__"})
                    q46Edit = QLineEdit(str(round(float(rpsel[46]),2)))
                    logger.debug("__init__(): q46Edit → %s", q46Edit, extra={"event.action": "__init__"})
                    q46Edit.setFixedWidth(150)
                    q46Edit.setAlignment(Qt.AlignRight)
                    q46Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q46Edit → %s", self, q46Edit, extra={"event.action": "__init__"})
                    q46Edit.textChanged.connect(self.q46Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q46Edit)
                    q46Edit.setValidator(input_validator)
                    
                    self.Sspuiten = QLabel()
                    logger.debug("__init__(): self.Sspuiten → %s", self.Sspuiten, extra={"event.action": "__init__"})
                    q47Edit = QLineEdit(str(round(float(rpsel[47]),2)))
                    logger.debug("__init__(): q47Edit → %s", q47Edit, extra={"event.action": "__init__"})
                    q47Edit.setFixedWidth(150)
                    q47Edit.setAlignment(Qt.AlignRight)
                    q47Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q47Edit → %s", self, q47Edit, extra={"event.action": "__init__"})
                    q47Edit.textChanged.connect(self.q47Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q47Edit)
                    q47Edit.setValidator(input_validator)
                    
                    self.Spuiten = QLabel()
                    logger.debug("__init__(): self.Spuiten → %s", self.Spuiten, extra={"event.action": "__init__"})
                    q48Edit = QLineEdit(str(round(float(rpsel[48]),2)))
                    logger.debug("__init__(): q48Edit → %s", q48Edit, extra={"event.action": "__init__"})
                    q48Edit.setFixedWidth(150)
                    q48Edit.setAlignment(Qt.AlignRight)
                    q48Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q48Edit → %s", self, q48Edit, extra={"event.action": "__init__"})
                    q48Edit.textChanged.connect(self.q48Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q48Edit)
                    q48Edit.setValidator(input_validator)
                    
                    self.Sponsen = QLabel()
                    logger.debug("__init__(): self.Sponsen → %s", self.Sponsen, extra={"event.action": "__init__"})
                    q49Edit = QLineEdit(str(round(float(rpsel[49]),2)))
                    logger.debug("__init__(): q49Edit → %s", q49Edit, extra={"event.action": "__init__"})
                    q49Edit.setFixedWidth(150)
                    q49Edit.setAlignment(Qt.AlignRight)
                    q49Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q49Edit → %s", self, q49Edit, extra={"event.action": "__init__"})
                    q49Edit.textChanged.connect(self.q49Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q49Edit)
                    q49Edit.setValidator(input_validator)
                    
                    self.Ponsen = QLabel()
                    logger.debug("__init__(): self.Ponsen → %s", self.Ponsen, extra={"event.action": "__init__"})
                    q50Edit = QLineEdit(str(round(float(rpsel[50]),2)))
                    logger.debug("__init__(): q50Edit → %s", q50Edit, extra={"event.action": "__init__"})
                    q50Edit.setFixedWidth(150)
                    q50Edit.setAlignment(Qt.AlignRight)
                    q50Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q50Edit → %s", self, q50Edit, extra={"event.action": "__init__"})
                    q50Edit.textChanged.connect(self.q50Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q50Edit)
                    q50Edit.setValidator(input_validator)
                    
                    self.Spersen = QLabel()
                    logger.debug("__init__(): self.Spersen → %s", self.Spersen, extra={"event.action": "__init__"})
                    q51Edit = QLineEdit(str(round(float(rpsel[51]),2)))
                    logger.debug("__init__(): q51Edit → %s", q51Edit, extra={"event.action": "__init__"})
                    q51Edit.setFixedWidth(150)
                    q51Edit.setAlignment(Qt.AlignRight)
                    q51Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q51Edit → %s", self, q51Edit, extra={"event.action": "__init__"})
                    q51Edit.textChanged.connect(self.q51Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q51Edit)
                    q51Edit.setValidator(input_validator)
                    
                    self.Persen = QLabel()
                    logger.debug("__init__(): self.Persen → %s", self.Persen, extra={"event.action": "__init__"})
                    q52Edit = QLineEdit(str(round(float(rpsel[52]),2)))
                    logger.debug("__init__(): q52Edit → %s", q52Edit, extra={"event.action": "__init__"})
                    q52Edit.setFixedWidth(150)
                    q52Edit.setAlignment(Qt.AlignRight)
                    q52Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q52Edit → %s", self, q52Edit, extra={"event.action": "__init__"})
                    q52Edit.textChanged.connect(self.q52Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q52Edit)
                    q52Edit.setValidator(input_validator)
                    
                    self.Sgritstralen = QLabel()
                    logger.debug("__init__(): self.Sgritstralen → %s", self.Sgritstralen, extra={"event.action": "__init__"})
                    q53Edit = QLineEdit(str(round(float(rpsel[53]),2)))
                    logger.debug("__init__(): q53Edit → %s", q53Edit, extra={"event.action": "__init__"})
                    q53Edit.setFixedWidth(150)
                    q53Edit.setAlignment(Qt.AlignRight)
                    q53Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q53Edit → %s", self, q53Edit, extra={"event.action": "__init__"})
                    q53Edit.textChanged.connect(self.q53Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q53Edit)
                    q53Edit.setValidator(input_validator)
                    
                    self.Gritstralen = QLabel()
                    logger.debug("__init__(): self.Gritstralen → %s", self.Gritstralen, extra={"event.action": "__init__"})
                    q54Edit = QLineEdit(str(round(float(rpsel[54]),2)))
                    logger.debug("__init__(): q54Edit → %s", q54Edit, extra={"event.action": "__init__"})
                    q54Edit.setFixedWidth(150)
                    q54Edit.setAlignment(Qt.AlignRight)
                    q54Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q54Edit → %s", self, q54Edit, extra={"event.action": "__init__"})
                    q54Edit.textChanged.connect(self.q54Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q54Edit)
                    q54Edit.setValidator(input_validator) 
                    
                    self.Smontage = QLabel()
                    logger.debug("__init__(): self.Smontage → %s", self.Smontage, extra={"event.action": "__init__"})
                    q55Edit = QLineEdit(str(round(float(rpsel[55]),2)))
                    logger.debug("__init__(): q55Edit → %s", q55Edit, extra={"event.action": "__init__"})
                    q55Edit.setFixedWidth(150)
                    q55Edit.setFont(QFont("Arial",10))
                    q55Edit.setAlignment(Qt.AlignRight)
                    logger.debug("__init__(self=%s): q55Edit → %s", self, q55Edit, extra={"event.action": "__init__"})
                    q55Edit.textChanged.connect(self.q55Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q55Edit)
                    q55Edit.setValidator(input_validator)
                                     
                    self.Montage = QLabel()
                    logger.debug("__init__(): self.Montage → %s", self.Montage, extra={"event.action": "__init__"})
                    q56Edit = QLineEdit(str(round(float(rpsel[56]),2)))
                    logger.debug("__init__(): q56Edit → %s", q56Edit, extra={"event.action": "__init__"})
                    q56Edit.setFixedWidth(150)
                    q56Edit.setAlignment(Qt.AlignRight)
                    q56Edit.setFont(QFont("Arial",10))
                    logger.debug("__init__(self=%s): q56Edit → %s", self, q56Edit, extra={"event.action": "__init__"})
                    q56Edit.textChanged.connect(self.q56Changed) 
                    rreg_ex = QRegExp("^[-+]?[0-9]*\\.?[0-9]+$")
                    input_validator = QRegExpValidator(reg_ex, q56Edit)
                    q56Edit.setValidator(input_validator)   
                                                                          
                    grid = QGridLayout()
                    grid.setSpacing(20)
                    
                    lbl1 = QLabel('Cluster number')
                    logger.debug("__init__(): lbl1 → %s", lbl1, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl1 → %s", self, lbl1, extra={"event.action": "__init__"})
                    lbl1.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl1, 1, 0)
                    
                    lbl2 = QLabel(clusternr)
                    logger.debug("__init__(): lbl2 → %s", lbl2, extra={"event.action": "__init__"})
                    grid.addWidget(lbl2, 1, 1)
                           
                    lbl3 = QLabel('Description')
                    logger.debug("__init__(): lbl3 → %s", lbl3, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl3 → %s", self, lbl3, extra={"event.action": "__init__"})
                    lbl3.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl3, 1, 2)
                    grid.addWidget(q1Edit, 1, 3, 1, 3) # RowSpan 1 ,ColumnSpan 3
                                                         
                    lbl4 = QLabel('Price')
                    logger.debug("__init__(): lbl4 → %s", lbl4, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl4 → %s", self, lbl4, extra={"event.action": "__init__"})
                    lbl4.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl4, 2, 0)
                    grid.addWidget(q2Edit, 2, 1)
                    
                    lbl5 = QLabel('Unit')
                    logger.debug("__init__(): lbl5 → %s", lbl5, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl5 → %s", self, lbl5, extra={"event.action": "__init__"})
                    lbl5.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl5, 2, 2)
                    grid.addWidget(q3Edit, 2, 3)
                    
                    lbl6 = QLabel('Materials')
                    logger.debug("__init__(): lbl6 → %s", lbl6, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl6 → %s", self, lbl6, extra={"event.action": "__init__"})
                    lbl6.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl6, 2, 4)
                    grid.addWidget(q4Edit, 2, 5)
                    
                    lbl7 = QLabel('Wages')
                    logger.debug("__init__(): lbl7 → %s", lbl7, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl7 → %s", self, lbl7, extra={"event.action": "__init__"})
                    lbl7.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl7, 2, 6)
                    grid.addWidget(q5Edit, 2, 7)
                    
                    lbl8 = QLabel('Services')
                    logger.debug("__init__(): lbl8 → %s", lbl8, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl8 → %s", self, lbl8, extra={"event.action": "__init__"})
                    lbl8.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl8, 3, 0)
                    grid.addWidget(q6Edit, 3, 1)
                    
                    lbl9 = QLabel('Equipment')
                    logger.debug("__init__(): lbl9 → %s", lbl9, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl9 → %s", self, lbl9, extra={"event.action": "__init__"})
                    lbl9.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl9, 3, 2)
                    grid.addWidget(q7Edit, 3, 3)
                    
                    lbl10 = QLabel('Hiring')
                    logger.debug("__init__(): lbl10 → %s", lbl10, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl10 → %s", self, lbl10, extra={"event.action": "__init__"})
                    lbl10.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl10, 3, 4)
                    grid.addWidget(q8Edit, 3, 5)
                    
                    lbl11 = QLabel('Set costs\nsawing')
                    logger.debug("__init__(): lbl11 → %s", lbl11, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl11 → %s", self, lbl11, extra={"event.action": "__init__"})
                    lbl11.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl11, 4, 0)
                    grid.addWidget(q9Edit, 4, 1)
                    
                    lbl12 = QLabel('Sawing')
                    logger.debug("__init__(): lbl12 → %s", lbl12, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl12 → %s", self, lbl12, extra={"event.action": "__init__"})
                    lbl12.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl12, 4, 2)
                    grid.addWidget(q10Edit, 4, 3)
                    
                    lbl13 = QLabel('Set costs\nplaning')
                    logger.debug("__init__(): lbl13 → %s", lbl13, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl13 → %s", self, lbl13, extra={"event.action": "__init__"})
                    lbl13.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl13, 4, 4)
                    grid.addWidget(q11Edit, 4, 5)
                      
                    lbl14 = QLabel('Planing')
                    logger.debug("__init__(): lbl14 → %s", lbl14, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl14 → %s", self, lbl14, extra={"event.action": "__init__"})
                    lbl14.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl14, 4, 6)
                    grid.addWidget(q12Edit, 4, 7)
                    
                    lbl15 = QLabel('Set costs\nstabbing')
                    logger.debug("__init__(): lbl15 → %s", lbl15, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl15 → %s", self, lbl15, extra={"event.action": "__init__"})
                    lbl15.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl15, 5, 0)
                    grid.addWidget(q13Edit, 5, 1)
                    
                    lbl16 = QLabel('Stabbing')
                    logger.debug("__init__(): lbl16 → %s", lbl16, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl16 → %s", self, lbl16, extra={"event.action": "__init__"})
                    lbl16.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl16, 5, 2)
                    grid.addWidget(q14Edit, 5, 3)
                    
                    lbl17 = QLabel('Set costs\ndrilling')
                    logger.debug("__init__(): lbl17 → %s", lbl17, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl17 → %s", self, lbl17, extra={"event.action": "__init__"})
                    lbl17.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl17, 5, 4)
                    grid.addWidget(q15Edit, 5, 5)
                    
                    lbl18 = QLabel('Drilling')
                    logger.debug("__init__(): lbl18 → %s", lbl18, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl18 → %s", self, lbl18, extra={"event.action": "__init__"})
                    lbl18.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl18, 5, 6)
                    grid.addWidget(q16Edit, 5, 7)
                    
                    lbl19 = QLabel('Set costs\nmilling')
                    logger.debug("__init__(): lbl19 → %s", lbl19, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl19 → %s", self, lbl19, extra={"event.action": "__init__"})
                    lbl19.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl19, 6, 0)
                    grid.addWidget(q17Edit, 6, 1)
                    
                    lbl20 = QLabel('Milling')
                    logger.debug("__init__(): lbl20 → %s", lbl20, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl20 → %s", self, lbl20, extra={"event.action": "__init__"})
                    lbl20.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl20, 6, 2)
                    grid.addWidget(q18Edit, 6, 3)
                    
                    lbl21 = QLabel('Set costs\nturning small')
                    logger.debug("__init__(): lbl21 → %s", lbl21, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl21 → %s", self, lbl21, extra={"event.action": "__init__"})
                    lbl21.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl21, 6, 4)
                    grid.addWidget(q19Edit, 6, 5)
                    
                    lbl22 = QLabel('Turning small')
                    logger.debug("__init__(): lbl22 → %s", lbl22, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl22 → %s", self, lbl22, extra={"event.action": "__init__"})
                    lbl22.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl22, 6, 6)
                    grid.addWidget(q20Edit, 6, 7)
                    
                    lbl23 = QLabel('Set costs\nturning big')
                    logger.debug("__init__(): lbl23 → %s", lbl23, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl23 → %s", self, lbl23, extra={"event.action": "__init__"})
                    lbl23.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl23, 7, 0)
                    grid.addWidget(q21Edit, 7, 1)
                    
                    lbl26 = QLabel('Turning big')
                    logger.debug("__init__(): lbl26 → %s", lbl26, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl26 → %s", self, lbl26, extra={"event.action": "__init__"})
                    lbl26.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl26, 7, 2)
                    grid.addWidget(q22Edit, 7, 3)
                    
                    lbl27 = QLabel('Set costs\nthreading')
                    logger.debug("__init__(): lbl27 → %s", lbl27, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl27 → %s", self, lbl27, extra={"event.action": "__init__"})
                    lbl27.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl27, 7, 4)
                    grid.addWidget(q23Edit, 7, 5)
                    
                    lbl28 = QLabel('Threading')
                    logger.debug("__init__(): lbl28 → %s", lbl28, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl28 → %s", self, lbl28, extra={"event.action": "__init__"})
                    lbl28.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl28, 7, 6)
                    grid.addWidget(q24Edit, 7, 7)
                    
                    lbl27 = QLabel('Set costs\nCNC turning')
                    lbl27.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl27, 8, 0)
                    grid.addWidget(q25Edit, 8, 1)
                    
                    lbl28 = QLabel('CNC turning')
                    lbl28.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl28, 8, 2)
                    grid.addWidget(q26Edit, 8, 3)
                    
                    lbl29 = QLabel('Set costs\nCNC milling')
                    logger.debug("__init__(): lbl29 → %s", lbl29, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl29 → %s", self, lbl29, extra={"event.action": "__init__"})
                    lbl29.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl29, 8, 4)
                    grid.addWidget(q27Edit, 8, 5)
                    
                    lbl30 = QLabel('CNC milling')
                    logger.debug("__init__(): lbl30 → %s", lbl30, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl30 → %s", self, lbl30, extra={"event.action": "__init__"})
                    lbl30.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl30, 8, 6)
                    grid.addWidget(q28Edit, 8, 7)
                    
                    lbl31 = QLabel('Set costs\ncutting')
                    logger.debug("__init__(): lbl31 → %s", lbl31, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl31 → %s", self, lbl31, extra={"event.action": "__init__"})
                    lbl31.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl31, 9, 0)
                    grid.addWidget(q29Edit, 9, 1)
                    
                    lbl32 = QLabel('Cutting')
                    logger.debug("__init__(): lbl32 → %s", lbl32, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl32 → %s", self, lbl32, extra={"event.action": "__init__"})
                    lbl32.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl32, 9, 2)
                    grid.addWidget(q30Edit, 9, 3)
                    
                    lbl33 = QLabel('Set costs\nfolding')
                    logger.debug("__init__(): lbl33 → %s", lbl33, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl33 → %s", self, lbl33, extra={"event.action": "__init__"})
                    lbl33.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl33, 9, 4)
                    grid.addWidget(q31Edit, 9, 5)
                    
                    lbl34 = QLabel('Folding')
                    logger.debug("__init__(): lbl34 → %s", lbl34, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl34 → %s", self, lbl34, extra={"event.action": "__init__"})
                    lbl34.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl34, 9, 6)
                    grid.addWidget(q32Edit, 9, 7)
                    
                    lbl35 = QLabel('Set costs\npunching')
                    logger.debug("__init__(): lbl35 → %s", lbl35, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl35 → %s", self, lbl35, extra={"event.action": "__init__"})
                    lbl35.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl35, 10, 0)
                    grid.addWidget(q33Edit, 10, 1)
                    
                    lbl36 = QLabel('Punching')
                    logger.debug("__init__(): lbl36 → %s", lbl36, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl36 → %s", self, lbl36, extra={"event.action": "__init__"})
                    lbl36.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl36, 10, 2)
                    grid.addWidget(q34Edit, 10, 3)
                    
                    lbl37 = QLabel('Set costs\nwelding Co2')
                    logger.debug("__init__(): lbl37 → %s", lbl37, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl37 → %s", self, lbl37, extra={"event.action": "__init__"})
                    lbl37.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl37, 10, 4)
                    grid.addWidget(q35Edit, 10, 5)
                    
                    lbl38 = QLabel('Welding Co2')
                    logger.debug("__init__(): lbl38 → %s", lbl38, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl38 → %s", self, lbl38, extra={"event.action": "__init__"})
                    lbl38.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl38, 10, 6)
                    grid.addWidget(q36Edit, 10, 7)
                    
                    lbl39 = QLabel('Set costs\nwelding hand')
                    logger.debug("__init__(): lbl39 → %s", lbl39, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl39 → %s", self, lbl39, extra={"event.action": "__init__"})
                    lbl39.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl39, 11, 0)
                    grid.addWidget(q37Edit, 11, 1)
                    
                    lbl40 = QLabel('Welding hand')
                    logger.debug("__init__(): lbl40 → %s", lbl40, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl40 → %s", self, lbl40, extra={"event.action": "__init__"})
                    lbl40.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl40, 11, 2)
                    grid.addWidget(q38Edit, 11, 3)
                    
                    lbl41 = QLabel('Set costs\npacking')
                    logger.debug("__init__(): lbl41 → %s", lbl41, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl41 → %s", self, lbl41, extra={"event.action": "__init__"})
                    lbl41.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl41, 11, 4)
                    grid.addWidget(q39Edit, 11, 5)
                        
                    lbl42 = QLabel('Packing')
                    logger.debug("__init__(): lbl42 → %s", lbl42, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl42 → %s", self, lbl42, extra={"event.action": "__init__"})
                    lbl42.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl42, 11, 6)
                    grid.addWidget(q40Edit, 11, 7)
                    
                    lbl43 = QLabel('Set costs\ngalvanise')
                    logger.debug("__init__(): lbl43 → %s", lbl43, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl43 → %s", self, lbl43, extra={"event.action": "__init__"})
                    lbl43.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl43, 12, 0)
                    grid.addWidget(q41Edit, 12, 1)
                    
                    lbl44 = QLabel('Galvanise')
                    logger.debug("__init__(): lbl44 → %s", lbl44, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl44 → %s", self, lbl44, extra={"event.action": "__init__"})
                    lbl44.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl44, 12, 2)
                    grid.addWidget(q42Edit, 12, 3)
                    
                    lbl45 = QLabel('Set costs\nmuffling')
                    logger.debug("__init__(): lbl45 → %s", lbl45, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl45 → %s", self, lbl45, extra={"event.action": "__init__"})
                    lbl45.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl45, 12, 4)
                    grid.addWidget(q43Edit, 12, 5)
                    
                    lbl46 = QLabel('Muffling')
                    logger.debug("__init__(): lbl46 → %s", lbl46, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl46 → %s", self, lbl46, extra={"event.action": "__init__"})
                    lbl46.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl46, 12, 6)
                    grid.addWidget(q44Edit, 12, 7)
                    
                    lbl47 = QLabel('Set costs\npainting')
                    logger.debug("__init__(): lbl47 → %s", lbl47, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl47 → %s", self, lbl47, extra={"event.action": "__init__"})
                    lbl47.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl47, 13, 0)
                    grid.addWidget(q45Edit, 13, 1)
                    
                    lbl48 = QLabel('Painting')
                    logger.debug("__init__(): lbl48 → %s", lbl48, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl48 → %s", self, lbl48, extra={"event.action": "__init__"})
                    lbl48.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl48, 13, 2)
                    grid.addWidget(q46Edit, 13, 3)
                    
                    lbl49 = QLabel('Set costs\nspraying')
                    logger.debug("__init__(): lbl49 → %s", lbl49, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl49 → %s", self, lbl49, extra={"event.action": "__init__"})
                    lbl49.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl49, 13, 4)
                    grid.addWidget(q47Edit, 13, 5)
                                                              
                    lbl50 = QLabel('Spraying')
                    logger.debug("__init__(): lbl50 → %s", lbl50, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl50 → %s", self, lbl50, extra={"event.action": "__init__"})
                    lbl50.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl50, 13, 6)
                    grid.addWidget(q48Edit, 13, 7)
                    
                    lbl51 = QLabel('Set costs\nstamping')
                    logger.debug("__init__(): lbl51 → %s", lbl51, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl51 → %s", self, lbl51, extra={"event.action": "__init__"})
                    lbl51.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl51, 14, 0)
                    grid.addWidget(q49Edit, 14, 1)
                 
                    lbl52 = QLabel('Stamping')
                    logger.debug("__init__(): lbl52 → %s", lbl52, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl52 → %s", self, lbl52, extra={"event.action": "__init__"})
                    lbl52.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl52, 14, 2)
                    grid.addWidget(q50Edit, 14, 3)
                    
                    lbl53 = QLabel('Set costs\npressing')
                    logger.debug("__init__(): lbl53 → %s", lbl53, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl53 → %s", self, lbl53, extra={"event.action": "__init__"})
                    lbl53.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl53, 14, 4)
                    grid.addWidget(q51Edit, 14, 5)
                    
                    lbl54 = QLabel('Pressing')
                    logger.debug("__init__(): lbl54 → %s", lbl54, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl54 → %s", self, lbl54, extra={"event.action": "__init__"})
                    lbl54.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl54, 14, 6)
                    grid.addWidget(q52Edit, 14, 7)
                    
                    lbl55 = QLabel('Set costs\ngrit blasting')
                    logger.debug("__init__(): lbl55 → %s", lbl55, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl55 → %s", self, lbl55, extra={"event.action": "__init__"})
                    lbl55.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl55, 15, 0)
                    grid.addWidget(q53Edit, 15, 1)
                    
                    lbl56 = QLabel('Grit blasting')
                    logger.debug("__init__(): lbl56 → %s", lbl56, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl56 → %s", self, lbl56, extra={"event.action": "__init__"})
                    lbl56.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl56, 15, 2)
                    grid.addWidget(q54Edit, 15, 3)
                    
                    lbl57 = QLabel('Set costs\nmounting')
                    logger.debug("__init__(): lbl57 → %s", lbl57, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl57 → %s", self, lbl57, extra={"event.action": "__init__"})
                    lbl57.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl57, 15, 4)
                    grid.addWidget(q55Edit, 15, 5)
                    
                    lbl58 = QLabel('Mounting')
                    logger.debug("__init__(): lbl58 → %s", lbl58, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl58 → %s", self, lbl58, extra={"event.action": "__init__"})
                    lbl58.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    grid.addWidget(lbl58, 15, 6)
                    grid.addWidget(q56Edit, 15, 7)
                          
                    lbl = QLabel()
                    logger.debug("__init__(): lbl → %s", lbl, extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): lbl → %s", self, lbl, extra={"event.action": "__init__"})
                    pixmap = QPixmap('./images/logos/verbinding.jpg')
                    logger.debug("__init__(): pixmap → %s", pixmap, extra={"event.action": "__init__"})
                    lbl.setPixmap(pixmap)
                    grid.addWidget(lbl, 0, 0, 1, 1, Qt.AlignRight)
                                     
                    logo = QLabel()
                    logger.debug("__init__(): logo → %s", logo, extra={"event.action": "__init__"})
                    pixmap = QPixmap('./images/logos/logo.jpg')
                    logo.setPixmap(pixmap)
                    logger.debug("__init__(self=%s): logo → %s", self, logo, extra={"event.action": "__init__"})
                    grid.addWidget(logo , 0, 7, 1 , 1, Qt.AlignRight)
                    
                    grid.addWidget(QLabel('Modify cluster'), 0, 1, 1, 8, Qt.AlignCenter)
                                                    
                    grid.addWidget(QLabel('\u00A9 2017 all rights reserved dj.jansen@casema.nl'), 17, 0, 1, 8, Qt.AlignCenter)
                      
                    self.setLayout(grid)
                    self.setGeometry(400, 50, 150, 150)
            
                    applyBtn = QPushButton('Modify')
                    logger.debug("__init__(): applyBtn → %s", applyBtn, extra={"event.action": "__init__"})
                    applyBtn.clicked.connect(self.accept)
            
                    grid.addWidget(applyBtn, 16, 7, 1, 1, Qt.AlignRight)
                    applyBtn.setFont(QFont("Arial",10))
                    applyBtn.setFixedWidth(90)
                    applyBtn.setStyleSheet("color: black;  background-color: gainsboro")
                    logger.debug("__init__(self=%s): applyBtn → %s", self, applyBtn, extra={"event.action": "__init__"})
                    
                    cancelBtn = QPushButton('Close')
                    logger.debug("__init__(): cancelBtn → %s", cancelBtn, extra={"event.action": "__init__"})
                    cancelBtn.clicked.connect(self.close)
            
                    grid.addWidget(cancelBtn, 16, 5, 1, 2, Qt.AlignRight)
                    cancelBtn.setFont(QFont("Arial",10))
                    cancelBtn.setFixedWidth(90)
                    logger.debug("<<< Exiting __init__()", extra={"event.action": "__init__"})
                    logger.debug("__init__(self=%s): cancelBtn → %s", self, cancelBtn, extra={"event.action": "__init__"})
                    cancelBtn.setStyleSheet("color: black;  background-color: gainsboro")
                                               
                def q1Changed(self,text):
                    logger.warning(">>> Entering q1Changed(text=%s)", text, extra={"event.action": "q1Changed", "logrite.text": text})
                    self.Omschrijving.setText(text)
                    logger.debug("<<< Exiting q1Changed(text=%s)", text, extra={"event.action": "q1Changed", "logrite.text": text})
            
                def q2Changed(self,text):
                    logger.warning(">>> Entering q2Changed(text=%s)", text, extra={"event.action": "q2Changed", "logrite.text": text})
                    self.Prijs.setText(text)
                    logger.debug("<<< Exiting q2Changed(text=%s)", text, extra={"event.action": "q2Changed", "logrite.text": text})
            
                def q3Changed(self,text):
                    logger.warning(">>> Entering q3Changed(text=%s)", text, extra={"event.action": "q3Changed", "logrite.text": text})
                    self.Eenheid.setText(text)
                    logger.debug("<<< Exiting q3Changed(text=%s)", text, extra={"event.action": "q3Changed", "logrite.text": text})
             
                def q4Changed(self,text):
                    logger.warning(">>> Entering q4Changed(text=%s)", text, extra={"event.action": "q4Changed", "logrite.text": text})
                    self.Materialen.setText(text)
                    logger.debug("<<< Exiting q4Changed(text=%s)", text, extra={"event.action": "q4Changed", "logrite.text": text})
                    
                def q5Changed(self,text):
                    logger.warning(">>> Entering q5Changed(text=%s)", text, extra={"event.action": "q5Changed", "logrite.text": text})
                    self.Lonen.setText(text)
                    logger.debug("<<< Exiting q5Changed(text=%s)", text, extra={"event.action": "q5Changed", "logrite.text": text})
                    
                def q6Changed(self,text):
                    logger.warning(">>> Entering q6Changed(text=%s)", text, extra={"event.action": "q6Changed", "logrite.text": text})
                    self.Diensten.setText(text)
                    logger.debug("<<< Exiting q6Changed(text=%s)", text, extra={"event.action": "q6Changed", "logrite.text": text})
                    
                def q7Changed(self,text):
                    logger.warning(">>> Entering q7Changed(text=%s)", text, extra={"event.action": "q7Changed", "logrite.text": text})
                    self.Materiëel.setText(text)
                    logger.debug("<<< Exiting q7Changed(text=%s)", text, extra={"event.action": "q7Changed", "logrite.text": text})
                    
                def q8Changed(self,text):
                    logger.warning(">>> Entering q8Changed(text=%s)", text, extra={"event.action": "q8Changed", "logrite.text": text})
                    self.Inhuur.setText(text)
                    logger.debug("<<< Exiting q8Changed(text=%s)", text, extra={"event.action": "q8Changed", "logrite.text": text})
                
                def q9Changed(self,text):
                    logger.warning(">>> Entering q9Changed(text=%s)", text, extra={"event.action": "q9Changed", "logrite.text": text})
                    self.Szagen.setText(text)
                    logger.debug("<<< Exiting q9Changed(text=%s)", text, extra={"event.action": "q9Changed", "logrite.text": text})
                    
                def q10Changed(self,text):
                    logger.warning(">>> Entering q10Changed(text=%s)", text, extra={"event.action": "q10Changed", "logrite.text": text})
                    self.Zagen.setText(text)
                    logger.debug("<<< Exiting q10Changed(text=%s)", text, extra={"event.action": "q10Changed", "logrite.text": text})
                       
                def q11Changed(self,text):
                    logger.warning(">>> Entering q11Changed(text=%s)", text, extra={"event.action": "q11Changed", "logrite.text": text})
                    self.Sschaven.setText(text)
                    logger.debug("<<< Exiting q11Changed(text=%s)", text, extra={"event.action": "q11Changed", "logrite.text": text})
                    
                def q12Changed(self,text):
                    logger.warning(">>> Entering q12Changed(text=%s)", text, extra={"event.action": "q12Changed", "logrite.text": text})
                    self.Schaven.setText(text)
                    logger.debug("<<< Exiting q12Changed(text=%s)", text, extra={"event.action": "q12Changed", "logrite.text": text})
                    
                def q13Changed(self,text):
                    logger.warning(">>> Entering q13Changed(text=%s)", text, extra={"event.action": "q13Changed", "logrite.text": text})
                    self.Ssteken.setText(text)
                    logger.debug("<<< Exiting q13Changed(text=%s)", text, extra={"event.action": "q13Changed", "logrite.text": text})
                    
                def q14Changed(self,text):
                    logger.warning(">>> Entering q14Changed(text=%s)", text, extra={"event.action": "q14Changed", "logrite.text": text})
                    self.Steken.setText(text)
                    logger.debug("<<< Exiting q14Changed(text=%s)", text, extra={"event.action": "q14Changed", "logrite.text": text})
                    
                def q15Changed(self,text):
                    logger.warning(">>> Entering q15Changed(text=%s)", text, extra={"event.action": "q15Changed", "logrite.text": text})
                    self.Sboren.setText(text)
                    logger.debug("<<< Exiting q15Changed(text=%s)", text, extra={"event.action": "q15Changed", "logrite.text": text})
                    
                def q16Changed(self,text):
                    logger.warning(">>> Entering q16Changed(text=%s)", text, extra={"event.action": "q16Changed", "logrite.text": text})
                    self.Boren.setText(text)
                    logger.debug("<<< Exiting q16Changed(text=%s)", text, extra={"event.action": "q16Changed", "logrite.text": text})
                    
                def q17Changed(self,text):
                    logger.warning(">>> Entering q17Changed(text=%s)", text, extra={"event.action": "q17Changed", "logrite.text": text})
                    self.Sfrezen.setText(text)
                    logger.debug("<<< Exiting q17Changed(text=%s)", text, extra={"event.action": "q17Changed", "logrite.text": text})
                    
                def q18Changed(self,text):
                    logger.warning(">>> Entering q18Changed(text=%s)", text, extra={"event.action": "q18Changed", "logrite.text": text})
                    self.Frezen.setText(text)
                    logger.debug("<<< Exiting q18Changed(text=%s)", text, extra={"event.action": "q18Changed", "logrite.text": text})
                    
                def q19Changed(self,text):
                    logger.warning(">>> Entering q19Changed(text=%s)", text, extra={"event.action": "q19Changed", "logrite.text": text})
                    self.Sdraaien_klein.setText(text)
                    logger.debug("<<< Exiting q19Changed(text=%s)", text, extra={"event.action": "q19Changed", "logrite.text": text})
                    
                def q20Changed(self,text):
                    logger.warning(">>> Entering q20Changed(text=%s)", text, extra={"event.action": "q20Changed", "logrite.text": text})
                    self.Draaien_klein.setText(text)
                    logger.debug("<<< Exiting q20Changed(text=%s)", text, extra={"event.action": "q20Changed", "logrite.text": text})
                    
                def q21Changed(self,text):
                    logger.warning(">>> Entering q21Changed(text=%s)", text, extra={"event.action": "q21Changed", "logrite.text": text})
                    self.Sdraaien_groot.setText(text)
                    logger.debug("<<< Exiting q21Changed(text=%s)", text, extra={"event.action": "q21Changed", "logrite.text": text})
                    
                def q22Changed(self,text):
                    logger.warning(">>> Entering q22Changed(text=%s)", text, extra={"event.action": "q22Changed", "logrite.text": text})
                    self.Draaien_groot.setText(text)
                    logger.debug("<<< Exiting q22Changed(text=%s)", text, extra={"event.action": "q22Changed", "logrite.text": text})
                    
                def q23Changed(self,text):
                    logger.warning(">>> Entering q23Changed(text=%s)", text, extra={"event.action": "q23Changed", "logrite.text": text})
                    self.Stappen.setText(text)
                    logger.debug("<<< Exiting q23Changed(text=%s)", text, extra={"event.action": "q23Changed", "logrite.text": text})
                    
                def q24Changed(self,text):
                    logger.warning(">>> Entering q24Changed(text=%s)", text, extra={"event.action": "q24Changed", "logrite.text": text})
                    self.Tappen.setText(text)
                    logger.debug("<<< Exiting q24Changed(text=%s)", text, extra={"event.action": "q24Changed", "logrite.text": text})
                    
                def q25Changed(self,text):
                    logger.warning(">>> Entering q25Changed(text=%s)", text, extra={"event.action": "q25Changed", "logrite.text": text})
                    self.Snube_draaien.setText(text)
                    logger.debug("<<< Exiting q25Changed(text=%s)", text, extra={"event.action": "q25Changed", "logrite.text": text})
                    
                def q26Changed(self,text):
                    logger.warning(">>> Entering q26Changed(text=%s)", text, extra={"event.action": "q26Changed", "logrite.text": text})
                    self.Nube_draaien.setText(text)
                    logger.debug("<<< Exiting q26Changed(text=%s)", text, extra={"event.action": "q26Changed", "logrite.text": text})
                    
                def q27Changed(self,text):
                    logger.warning(">>> Entering q27Changed(text=%s)", text, extra={"event.action": "q27Changed", "logrite.text": text})
                    self.Snube_bewerken.setText(text)
                    logger.debug("<<< Exiting q27Changed(text=%s)", text, extra={"event.action": "q27Changed", "logrite.text": text})
                    
                def q28Changed(self,text):
                    logger.warning(">>> Entering q28Changed(text=%s)", text, extra={"event.action": "q28Changed", "logrite.text": text})
                    self.Nube_bewerken.setText(text)
                    logger.debug("<<< Exiting q28Changed(text=%s)", text, extra={"event.action": "q28Changed", "logrite.text": text})
                    
                def q29Changed(self,text):
                    logger.warning(">>> Entering q29Changed(text=%s)", text, extra={"event.action": "q29Changed", "logrite.text": text})
                    self.Sknippen.setText(text)
                    logger.debug("<<< Exiting q29Changed(text=%s)", text, extra={"event.action": "q29Changed", "logrite.text": text})
                    
                def q30Changed(self,text):
                    logger.warning(">>> Entering q30Changed(text=%s)", text, extra={"event.action": "q30Changed", "logrite.text": text})
                    self.Knippen.setText(text)
                    logger.debug("<<< Exiting q30Changed(text=%s)", text, extra={"event.action": "q30Changed", "logrite.text": text})
                    
                def q31Changed(self,text):
                    logger.warning(">>> Entering q31Changed(text=%s)", text, extra={"event.action": "q31Changed", "logrite.text": text})
                    self.Skanten.setText(text)
                    logger.debug("<<< Exiting q31Changed(text=%s)", text, extra={"event.action": "q31Changed", "logrite.text": text})
               
                def q32Changed(self,text):
                    logger.warning(">>> Entering q32Changed(text=%s)", text, extra={"event.action": "q32Changed", "logrite.text": text})
                    self.Kanten.setText(text)
                    logger.debug("<<< Exiting q32Changed(text=%s)", text, extra={"event.action": "q32Changed", "logrite.text": text})
                    
                def q33Changed(self,text):
                    logger.warning(">>> Entering q33Changed(text=%s)", text, extra={"event.action": "q33Changed", "logrite.text": text})
                    self.Sstansen.setText(text)
                    logger.debug("<<< Exiting q33Changed(text=%s)", text, extra={"event.action": "q33Changed", "logrite.text": text})
                                     
                def q34Changed(self,text):
                    logger.warning(">>> Entering q34Changed(text=%s)", text, extra={"event.action": "q34Changed", "logrite.text": text})
                    self.Stansen.setText(text)   
                    logger.debug("<<< Exiting q34Changed(text=%s)", text, extra={"event.action": "q34Changed", "logrite.text": text})
                    
                def q35Changed(self,text):
                    logger.warning(">>> Entering q35Changed(text=%s)", text, extra={"event.action": "q35Changed", "logrite.text": text})
                    self.Slassen_CO2.setText(text)
                    logger.debug("<<< Exiting q35Changed(text=%s)", text, extra={"event.action": "q35Changed", "logrite.text": text})

                def q36Changed(self,text):
                    logger.warning(">>> Entering q36Changed(text=%s)", text, extra={"event.action": "q36Changed", "logrite.text": text})
                    self.Lassen_CO2.setText(text) 
                    logger.debug("<<< Exiting q36Changed(text=%s)", text, extra={"event.action": "q36Changed", "logrite.text": text})

                def q37Changed(self,text):
                    logger.warning(">>> Entering q37Changed(text=%s)", text, extra={"event.action": "q37Changed", "logrite.text": text})
                    self.Slassen_hand.setText(text)
                    logger.debug("<<< Exiting q37Changed(text=%s)", text, extra={"event.action": "q37Changed", "logrite.text": text})

                def q38Changed(self,text):
                    logger.warning(">>> Entering q38Changed(text=%s)", text, extra={"event.action": "q38Changed", "logrite.text": text})
                    self.Lassen_hand.setText(text)  
                    logger.debug("<<< Exiting q38Changed(text=%s)", text, extra={"event.action": "q38Changed", "logrite.text": text})

                def q39Changed(self,text):
                    logger.warning(">>> Entering q39Changed(text=%s)", text, extra={"event.action": "q39Changed", "logrite.text": text})
                    self.Sverpakken.setText(text)  
                    logger.debug("<<< Exiting q39Changed(text=%s)", text, extra={"event.action": "q39Changed", "logrite.text": text})

                def q40Changed(self,text):
                    logger.warning(">>> Entering q40Changed(text=%s)", text, extra={"event.action": "q40Changed", "logrite.text": text})
                    self.Verpakken.setText(text)  
                    logger.debug("<<< Exiting q40Changed(text=%s)", text, extra={"event.action": "q40Changed", "logrite.text": text})

                def q41Changed(self,text):
                    logger.warning(">>> Entering q41Changed(text=%s)", text, extra={"event.action": "q41Changed", "logrite.text": text})
                    self.Sverzinken.setText(text)  
                    logger.debug("<<< Exiting q41Changed(text=%s)", text, extra={"event.action": "q41Changed", "logrite.text": text})

                def q42Changed(self,text):
                    logger.warning(">>> Entering q42Changed(text=%s)", text, extra={"event.action": "q42Changed", "logrite.text": text})
                    self.Verzinken.setText(text)  
                    logger.debug("<<< Exiting q42Changed(text=%s)", text, extra={"event.action": "q42Changed", "logrite.text": text})

                def q43Changed(self,text):
                    logger.warning(">>> Entering q43Changed(text=%s)", text, extra={"event.action": "q43Changed", "logrite.text": text})
                    self.Smoffelen.setText(text)  
                    logger.debug("<<< Exiting q43Changed(text=%s)", text, extra={"event.action": "q43Changed", "logrite.text": text})

                def q44Changed(self,text):
                    logger.warning(">>> Entering q44Changed(text=%s)", text, extra={"event.action": "q44Changed", "logrite.text": text})
                    self.Moffelen.setText(text)  
                    logger.debug("<<< Exiting q44Changed(text=%s)", text, extra={"event.action": "q44Changed", "logrite.text": text})

                def q45Changed(self,text):
                    logger.warning(">>> Entering q45Changed(text=%s)", text, extra={"event.action": "q45Changed", "logrite.text": text})
                    self.Sschilderen.setText(text)  
                    logger.debug("<<< Exiting q45Changed(text=%s)", text, extra={"event.action": "q45Changed", "logrite.text": text})

                def q46Changed(self,text):
                    logger.warning(">>> Entering q46Changed(text=%s)", text, extra={"event.action": "q46Changed", "logrite.text": text})
                    self.Schilderen.setText(text)  
                    logger.debug("<<< Exiting q46Changed(text=%s)", text, extra={"event.action": "q46Changed", "logrite.text": text})

                def q47Changed(self,text):
                    logger.warning(">>> Entering q47Changed(text=%s)", text, extra={"event.action": "q47Changed", "logrite.text": text})
                    self.Sspuiten.setText(text) 
                    logger.debug("<<< Exiting q47Changed(text=%s)", text, extra={"event.action": "q47Changed", "logrite.text": text})

                def q48Changed(self,text):
                    logger.warning(">>> Entering q48Changed(text=%s)", text, extra={"event.action": "q48Changed", "logrite.text": text})
                    self.Spuiten.setText(text) 
                    logger.debug("<<< Exiting q48Changed(text=%s)", text, extra={"event.action": "q48Changed", "logrite.text": text})

                def q49Changed(self,text):
                    logger.warning(">>> Entering q49Changed(text=%s)", text, extra={"event.action": "q49Changed", "logrite.text": text})
                    self.Sponsen.setText(text) 
                    logger.debug("<<< Exiting q49Changed(text=%s)", text, extra={"event.action": "q49Changed", "logrite.text": text})

                def q50Changed(self,text):
                    logger.warning(">>> Entering q50Changed(text=%s)", text, extra={"event.action": "q50Changed", "logrite.text": text})
                    self.Ponsen.setText(text) 
                    logger.debug("<<< Exiting q50Changed(text=%s)", text, extra={"event.action": "q50Changed", "logrite.text": text})

                def q51Changed(self,text):
                    logger.warning(">>> Entering q51Changed(text=%s)", text, extra={"event.action": "q51Changed", "logrite.text": text})
                    self.Spersen.setText(text) 
                    logger.debug("<<< Exiting q51Changed(text=%s)", text, extra={"event.action": "q51Changed", "logrite.text": text})

                def q52Changed(self,text):
                    logger.warning(">>> Entering q52Changed(text=%s)", text, extra={"event.action": "q52Changed", "logrite.text": text})
                    self.Persen.setText(text) 
                    logger.debug("<<< Exiting q52Changed(text=%s)", text, extra={"event.action": "q52Changed", "logrite.text": text})

                def q53Changed(self,text):
                    logger.warning(">>> Entering q53Changed(text=%s)", text, extra={"event.action": "q53Changed", "logrite.text": text})
                    self.Sgritstralen.setText(text) 
                    logger.debug("<<< Exiting q53Changed(text=%s)", text, extra={"event.action": "q53Changed", "logrite.text": text})

                def q54Changed(self,text):
                    logger.warning(">>> Entering q54Changed(text=%s)", text, extra={"event.action": "q54Changed", "logrite.text": text})
                    self.Gritstralen.setText(text)  
                    logger.debug("<<< Exiting q54Changed(text=%s)", text, extra={"event.action": "q54Changed", "logrite.text": text})

                def q55Changed(self,text):
                    logger.warning(">>> Entering q55Changed(text=%s)", text, extra={"event.action": "q55Changed", "logrite.text": text})
                    self.Smontage.setText(text)  
                    logger.debug("<<< Exiting q55Changed(text=%s)", text, extra={"event.action": "q55Changed", "logrite.text": text})

                def q56Changed(self,text):
                    logger.warning(">>> Entering q56Changed(text=%s)", text, extra={"event.action": "q56Changed", "logrite.text": text})
                    self.Montage.setText(text)                                
                    logger.debug("<<< Exiting q56Changed(text=%s)", text, extra={"event.action": "q56Changed", "logrite.text": text})
             
                def returnq1(self):
                    logger.warning(">>> Entering returnq1()", extra={"event.action": "returnq1"})
                    logger.debug("<<< Exiting returnq1()", extra={"event.action": "returnq1"})
                    return self.Omschrijving.text()
                
                def returnq2(self):
                    logger.warning(">>> Entering returnq2()", extra={"event.action": "returnq2"})
                    logger.debug("<<< Exiting returnq2()", extra={"event.action": "returnq2"})
                    return self.Prijs.text()
                
                def returnq3(self):
                    logger.warning(">>> Entering returnq3()", extra={"event.action": "returnq3"})
                    logger.debug("<<< Exiting returnq3()", extra={"event.action": "returnq3"})
                    return self.Eenheid.text()
                
                def returnq4(self):
                    logger.warning(">>> Entering returnq4()", extra={"event.action": "returnq4"})
                    logger.debug("<<< Exiting returnq4()", extra={"event.action": "returnq4"})
                    return self.Materialen.text()
            
                def returnq5(self):
                    logger.warning(">>> Entering returnq5()", extra={"event.action": "returnq5"})
                    logger.debug("<<< Exiting returnq5()", extra={"event.action": "returnq5"})
                    return self.Lonen.text()
            
                def returnq6(self):
                    logger.warning(">>> Entering returnq6()", extra={"event.action": "returnq6"})
                    logger.debug("<<< Exiting returnq6()", extra={"event.action": "returnq6"})
                    return self.Diensten.text()
                
                def returnq7(self):
                    logger.warning(">>> Entering returnq7()", extra={"event.action": "returnq7"})
                    logger.debug("<<< Exiting returnq7()", extra={"event.action": "returnq7"})
                    return self.Materiëel.text()
                      
                def returnq8(self):
                    logger.warning(">>> Entering returnq8()", extra={"event.action": "returnq8"})
                    logger.debug("<<< Exiting returnq8()", extra={"event.action": "returnq8"})
                    return self.Inhuur.text()
                
                def returnq9(self):
                    logger.warning(">>> Entering returnq9()", extra={"event.action": "returnq9"})
                    logger.debug("<<< Exiting returnq9()", extra={"event.action": "returnq9"})
                    return self.Szagen.text()
                
                def returnq10(self):
                    logger.warning(">>> Entering returnq10()", extra={"event.action": "returnq10"})
                    logger.debug("<<< Exiting returnq10()", extra={"event.action": "returnq10"})
                    return self.Zagen.text()
                
                def returnq11(self):
                    logger.warning(">>> Entering returnq11()", extra={"event.action": "returnq11"})
                    logger.debug("<<< Exiting returnq11()", extra={"event.action": "returnq11"})
                    return self.Sschaven.text()
                
                def returnq12(self):
                    logger.warning(">>> Entering returnq12()", extra={"event.action": "returnq12"})
                    logger.debug("<<< Exiting returnq12()", extra={"event.action": "returnq12"})
                    return self.Schaven.text()
                
                def returnq13(self):
                    logger.warning(">>> Entering returnq13()", extra={"event.action": "returnq13"})
                    logger.debug("<<< Exiting returnq13()", extra={"event.action": "returnq13"})
                    return self.Ssteken.text()
                
                def returnq14(self):
                    logger.warning(">>> Entering returnq14()", extra={"event.action": "returnq14"})
                    logger.debug("<<< Exiting returnq14()", extra={"event.action": "returnq14"})
                    return self.Steken.text()
                
                def returnq15(self):
                    logger.warning(">>> Entering returnq15()", extra={"event.action": "returnq15"})
                    logger.debug("<<< Exiting returnq15()", extra={"event.action": "returnq15"})
                    return self.Sboren.text()
                
                def returnq16(self):
                    logger.warning(">>> Entering returnq16()", extra={"event.action": "returnq16"})
                    logger.debug("<<< Exiting returnq16()", extra={"event.action": "returnq16"})
                    return self.Boren.text()
                
                def returnq17(self):
                    logger.warning(">>> Entering returnq17()", extra={"event.action": "returnq17"})
                    logger.debug("<<< Exiting returnq17()", extra={"event.action": "returnq17"})
                    return self.Sfrezen.text()
                
                def returnq18(self):
                    logger.warning(">>> Entering returnq18()", extra={"event.action": "returnq18"})
                    logger.debug("<<< Exiting returnq18()", extra={"event.action": "returnq18"})
                    return self.Frezen.text()
                
                def returnq19(self):
                    logger.warning(">>> Entering returnq19()", extra={"event.action": "returnq19"})
                    logger.debug("<<< Exiting returnq19()", extra={"event.action": "returnq19"})
                    return self.Sdraaien_klein.text()
                
                def returnq20(self):
                    logger.warning(">>> Entering returnq20()", extra={"event.action": "returnq20"})
                    logger.debug("<<< Exiting returnq20()", extra={"event.action": "returnq20"})
                    return self.Draaien_klein.text()
                
                def returnq21(self):
                    logger.warning(">>> Entering returnq21()", extra={"event.action": "returnq21"})
                    logger.debug("<<< Exiting returnq21()", extra={"event.action": "returnq21"})
                    return self.Sdraaien_groot.text()
                
                def returnq22(self):
                    logger.warning(">>> Entering returnq22()", extra={"event.action": "returnq22"})
                    logger.debug("<<< Exiting returnq22()", extra={"event.action": "returnq22"})
                    return self.Draaien_groot.text()
                
                def returnq23(self):
                    logger.warning(">>> Entering returnq23()", extra={"event.action": "returnq23"})
                    logger.debug("<<< Exiting returnq23()", extra={"event.action": "returnq23"})
                    return self.Stappen.text()
              
                def returnq24(self):
                    logger.warning(">>> Entering returnq24()", extra={"event.action": "returnq24"})
                    logger.debug("<<< Exiting returnq24()", extra={"event.action": "returnq24"})
                    return self.Tappen.text()
                
                def returnq25(self):
                    logger.warning(">>> Entering returnq25()", extra={"event.action": "returnq25"})
                    logger.debug("<<< Exiting returnq25()", extra={"event.action": "returnq25"})
                    return self.Snube_draaien.text()
                
                def returnq26(self):
                    logger.warning(">>> Entering returnq26()", extra={"event.action": "returnq26"})
                    logger.debug("<<< Exiting returnq26()", extra={"event.action": "returnq26"})
                    return self.Nube_draaien.text()
              
                def returnq27(self):
                    logger.warning(">>> Entering returnq27()", extra={"event.action": "returnq27"})
                    logger.debug("<<< Exiting returnq27()", extra={"event.action": "returnq27"})
                    return self.Snube_bewerken.text()
                
                def returnq28(self):
                    logger.warning(">>> Entering returnq28()", extra={"event.action": "returnq28"})
                    logger.debug("<<< Exiting returnq28()", extra={"event.action": "returnq28"})
                    return self.Nube_bewerken.text()
                
                def returnq29(self):
                    logger.warning(">>> Entering returnq29()", extra={"event.action": "returnq29"})
                    logger.debug("<<< Exiting returnq29()", extra={"event.action": "returnq29"})
                    return self.Sknippen.text()
        
                def returnq30(self):
                    logger.warning(">>> Entering returnq30()", extra={"event.action": "returnq30"})
                    logger.debug("<<< Exiting returnq30()", extra={"event.action": "returnq30"})
                    return self.Knippen.text()
                
                def returnq31(self):
                    logger.warning(">>> Entering returnq31()", extra={"event.action": "returnq31"})
                    logger.debug("<<< Exiting returnq31()", extra={"event.action": "returnq31"})
                    return self.Skanten.text()
                
                def returnq32(self):
                    logger.warning(">>> Entering returnq32()", extra={"event.action": "returnq32"})
                    logger.debug("<<< Exiting returnq32()", extra={"event.action": "returnq32"})
                    return self.Kanten.text()
                
                def returnq33(self):
                    logger.warning(">>> Entering returnq33()", extra={"event.action": "returnq33"})
                    logger.debug("<<< Exiting returnq33()", extra={"event.action": "returnq33"})
                    return self.Sstansen.text()
                
                def returnq34(self):
                    logger.warning(">>> Entering returnq34()", extra={"event.action": "returnq34"})
                    logger.debug("<<< Exiting returnq34()", extra={"event.action": "returnq34"})
                    return self.Stansen.text()
                
                def returnq35(self):
                    logger.warning(">>> Entering returnq35()", extra={"event.action": "returnq35"})
                    logger.debug("<<< Exiting returnq35()", extra={"event.action": "returnq35"})
                    return self.Slassen_CO2.text()
                
                def returnq36(self):
                    logger.warning(">>> Entering returnq36()", extra={"event.action": "returnq36"})
                    logger.debug("<<< Exiting returnq36()", extra={"event.action": "returnq36"})
                    return self.Lassen_CO2.text()
                
                def returnq37(self):
                    logger.warning(">>> Entering returnq37()", extra={"event.action": "returnq37"})
                    logger.debug("<<< Exiting returnq37()", extra={"event.action": "returnq37"})
                    return self.Slassen_hand.text()
                
                def returnq38(self):
                    logger.warning(">>> Entering returnq38()", extra={"event.action": "returnq38"})
                    logger.debug("<<< Exiting returnq38()", extra={"event.action": "returnq38"})
                    return self.Lassen_hand.text()
                
                def returnq39(self):
                    logger.warning(">>> Entering returnq39()", extra={"event.action": "returnq39"})
                    logger.debug("<<< Exiting returnq39()", extra={"event.action": "returnq39"})
                    return self.Sverpakken.text()
                
                def returnq40(self):
                    logger.warning(">>> Entering returnq40()", extra={"event.action": "returnq40"})
                    logger.debug("<<< Exiting returnq40()", extra={"event.action": "returnq40"})
                    return self.Verpakken.text()
                
                def returnq41(self):
                    logger.warning(">>> Entering returnq41()", extra={"event.action": "returnq41"})
                    logger.debug("<<< Exiting returnq41()", extra={"event.action": "returnq41"})
                    return self.Sverzinken.text()
                
                def returnq42(self):
                    logger.warning(">>> Entering returnq42()", extra={"event.action": "returnq42"})
                    logger.debug("<<< Exiting returnq42()", extra={"event.action": "returnq42"})
                    return self.Verzinken.text()
                
                def returnq43(self):
                    logger.warning(">>> Entering returnq43()", extra={"event.action": "returnq43"})
                    logger.debug("<<< Exiting returnq43()", extra={"event.action": "returnq43"})
                    return self.Smoffelen.text()
                
                def returnq44(self):
                    logger.warning(">>> Entering returnq44()", extra={"event.action": "returnq44"})
                    logger.debug("<<< Exiting returnq44()", extra={"event.action": "returnq44"})
                    return self.Moffelen.text()
                
                def returnq45(self):
                    logger.warning(">>> Entering returnq45()", extra={"event.action": "returnq45"})
                    logger.debug("<<< Exiting returnq45()", extra={"event.action": "returnq45"})
                    return self.Sschilderen.text()
                
                def returnq46(self):
                    logger.warning(">>> Entering returnq46()", extra={"event.action": "returnq46"})
                    logger.debug("<<< Exiting returnq46()", extra={"event.action": "returnq46"})
                    return self.Schilderen.text()
                
                def returnq47(self):
                    logger.warning(">>> Entering returnq47()", extra={"event.action": "returnq47"})
                    logger.debug("<<< Exiting returnq47()", extra={"event.action": "returnq47"})
                    return self.Sspuiten.text()
                
                def returnq48(self):
                    logger.warning(">>> Entering returnq48()", extra={"event.action": "returnq48"})
                    logger.debug("<<< Exiting returnq48()", extra={"event.action": "returnq48"})
                    return self.Spuiten.text()
                
                def returnq49(self):
                    logger.warning(">>> Entering returnq49()", extra={"event.action": "returnq49"})
                    logger.debug("<<< Exiting returnq49()", extra={"event.action": "returnq49"})
                    return self.Sponsen.text()
                
                def returnq50(self):
                    logger.warning(">>> Entering returnq50()", extra={"event.action": "returnq50"})
                    logger.debug("<<< Exiting returnq50()", extra={"event.action": "returnq50"})
                    return self.Ponsen.text()
                
                def returnq51(self):
                    logger.warning(">>> Entering returnq51()", extra={"event.action": "returnq51"})
                    logger.debug("<<< Exiting returnq51()", extra={"event.action": "returnq51"})
                    return self.Spersen.text()
                
                def returnq52(self):
                    logger.warning(">>> Entering returnq52()", extra={"event.action": "returnq52"})
                    logger.debug("<<< Exiting returnq52()", extra={"event.action": "returnq52"})
                    return self.Persen.text()
                
                def returnq53(self):
                    logger.warning(">>> Entering returnq53()", extra={"event.action": "returnq53"})
                    logger.debug("<<< Exiting returnq53()", extra={"event.action": "returnq53"})
                    return self.Sgritstralen.text()
                
                def returnq54(self):
                    logger.warning(">>> Entering returnq54()", extra={"event.action": "returnq54"})
                    logger.debug("<<< Exiting returnq54()", extra={"event.action": "returnq54"})
                    return self.Gritstralen.text()
                
                def returnq55(self):
                    logger.warning(">>> Entering returnq55()", extra={"event.action": "returnq55"})
                    logger.debug("<<< Exiting returnq55()", extra={"event.action": "returnq55"})
                    return self.Smontage.text()
                
                def returnq56(self):
                    logger.warning(">>> Entering returnq56()", extra={"event.action": "returnq56"})
                    logger.debug("<<< Exiting returnq56()", extra={"event.action": "returnq56"})
                    return self.Montage.text()
                                              
                @staticmethod
                def getData(parent=None):
                    dialog = MainWindow()
                    dialog.exec_()
                    return [dialog.returnq1(), dialog.returnq2(), dialog.returnq3(),\
                            dialog.returnq4(), dialog.returnq5(), dialog.returnq6(),\
                            dialog.returnq7(), dialog.returnq8(), dialog.returnq9(),\
                            dialog.returnq10(), dialog.returnq11(), dialog.returnq12(),\
                            dialog.returnq13(), dialog.returnq14(), dialog.returnq15(),\
                            dialog.returnq16(), dialog.returnq17(), dialog.returnq18(),\
                            dialog.returnq19(), dialog.returnq20(), dialog.returnq21(),\
                            dialog.returnq22(), dialog.returnq23(), dialog.returnq24(),\
                            dialog.returnq25(), dialog.returnq26(), dialog.returnq27(),\
                            dialog.returnq28(), dialog.returnq29(), dialog.returnq30(),\
                            dialog.returnq31(), dialog.returnq32(), dialog.returnq33(),\
                            dialog.returnq34(), dialog.returnq35(), dialog.returnq36(),\
                            dialog.returnq37(), dialog.returnq38(), dialog.returnq39(),\
                            dialog.returnq40(), dialog.returnq41(), dialog.returnq42(),\
                            dialog.returnq43(), dialog.returnq44(), dialog.returnq45(),\
                            dialog.returnq46(), dialog.returnq47(), dialog.returnq48(),\
                            dialog.returnq49(), dialog.returnq50(), dialog.returnq51(),\
                            dialog.returnq52(), dialog.returnq53(), dialog.returnq54(),\
                            dialog.returnq55(), dialog.returnq56()]
                            
            mainWin = MainWindow()
            data = mainWin.getData()
            
            chflag = 0
            for k in range(0, 56):
                if data[k]:
                    chflag = 1
            if chflag == 0:
                return
            if data[0]:
                ms0 = str(data[0])
            else:
                ms0 = rpsel[1]
            if data[2]:
                mf2 = data[2]
            else:
                mf2= rpsel[3]  
            if data[3]:
                mf3 = float(data[3])
            else:
                mf3= rpsel[4]
            if data[5]:
                mf5 = float(data[5])
            else:
                mf5= rpsel[6]
            if data[8]:
                mf8 = float(data[8])
            else:
                mf8 = rpsel[9]
            if data[9]:
                mf9 = float(data[9])
            else:
                mf9= rpsel[10]
            if data[10]:
                mf10 = float(data[10])
            else:
                mf10= rpsel[11]     
            if data[11]:
                mf11 = float(data[11])
            else:
                mf11= rpsel[12]     
            if data[12]:
                mf12 = float(data[12])
            else:
                mf12= rpsel[13]
            if data[13]:
                mf13 = float(data[13])
            else:
                mf13= rpsel[14]
            if data[14]:
                mf14 = float(data[14])
            else:
                mf14= rpsel[15]
            if data[15]:
                mf15 = float(data[15])
            else:
                mf15= rpsel[16]
            if data[16]:
                mf16 = float(data[16])
            else:
                mf16= rpsel[17]
            if data[17]:
                mf17 = float(data[17])
            else:
                mf17 = rpsel[18]
            if data[18]:
                mf18 = float(data[18])
            else:
                mf18= rpsel[19]
            if data[19]:
                mf19 = float(data[19])
            else:
                mf19= rpsel[20]
            if data[20]:
                mf20 = float(data[20])
            else:
                mf20= rpsel[21]
            if data[21]:
                mf21 = float(data[21])
            else:
                mf21= rpsel[22]
            if data[22]:
                mf22 = data[22]
            else:
                mf22= rpsel[23]
            if data[23]:
                mf23 = float(data[23])
            else:
                mf23= rpsel[24]
            if data[24]:
                mf24 = float(data[24])
            else:
                mf24 = rpsel[25]
            if data[25]:
                mf25 = float(data[25])
            else:
                mf25 = rpsel[26]
            if data[26]:
                mf26 = float(data[26])
            else:
                mf26 = rpsel[27]
            if data[27]:
                mf27 = float(data[27])
            else:
                mf27 = rpsel[28]
            if data[28]:
                mf28 = float(data[28])
            else:
                mf28 = rpsel[29]
            if data[29]:
                mf29 = float(data[29])
            else:
                mf29 = rpsel[30]
            if data[30]:
                mf30 = float(data[30])
            else:
                mf30 = rpsel[31]
            if data[31]:
                mf31 = float(data[31])
            else:
                mf31 = rpsel[32]
            if data[32]:
                mf32 = float(data[32])
            else:
                mf32 = rpsel[33]
            if data[33]:
                mf33 = float(data[33])
            else:
                mf33 = rpsel[34]
            if data[34]:
                mf34 = float(data[34])
            else:
                mf34 = rpsel[35]
            if data[35]:
                mf35 = float(data[35])
            else:
                mf35 = rpsel[36]
            if data[36]:
                mf36 = float(data[36])
            else:
                mf36 = rpsel[37]
            if data[37]:
                mf37 = float(data[37])
            else:
                mf37 = rpsel[38]
            if data[38]:
                mf38 = float(data[38])
            else:
                mf38 = rpsel[39]
            if data[39]:
                mf39 = float(data[39])
            else:
                mf39 = rpsel[40]    
            if data[40]:
                mf40 = float(data[40])
            else:
                mf40 = rpsel[41]
            if data[41]:
                mf41 = float(data[41])
            else:
                mf41 = rpsel[42]
            if data[42]:
                mf42 = float(data[42])
            else:
                mf42 = rpsel[43]
            if data[43]:
                mf43 = float(data[43])
            else:
                mf43 = rpsel[44]
            if data[44]:
                mf44 = float(data[44])
            else:
                mf44 = rpsel[45]
            if data[45]:
                mf45 = float(data[45])
            else:
                mf45 = rpsel[46]
            if data[46]:
                mf46 = float(data[46])
            else:
                mf46 = rpsel[47]
            if data[47]:
                mf47 = float(data[47])
            else:
                mf47 = rpsel[48]
            if data[48]:
                mf48 = float(data[48])
            else:
                mf48 = rpsel[49]
            if data[49]:
                mf49 = float(data[49])
            else:
                mf49 = rpsel[50]
            if data[50]:
                mf50 = float(data[50])
            else:
                mf50 = rpsel[51]
            if data[51]:
                mf51 = float(data[51])
            else:
                mf51 = rpsel[52]
            if data[52]:
                mf52 = float(data[52])
            else:
                mf52 = rpsel[53]
            if data[53]:
                mf53 = float(data[53])
            else:
                mf53 = rpsel[54]
            if data[54]:
                mf54 = float(data[54])
            else:
                mf54 = rpsel[55]
            if data[55]:
                mf55 = float(data[55])
            else:
                mf55 = rpsel[56]
                
            metadata = MetaData()       
            params_hours = Table('params_hours', metadata,
                Column('rateID', Integer, primary_key=True),
                Column('hourly_tariff', Float),
                Column('item', String))
            
            engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
            con = engine.connect()
            selpar = select([params_hours]).order_by(params_hours.c.paramID)
            rppar = con.execute(selpar).fetchall()
                                                                 
            upd = update(iclusters).where(iclusters.c.iclusterID == clusternr).values(\
                omschrijving=ms0, eenheid=mf2, materialen=mf3, diensten = mf5,\
                szagen=mf8,zagen=mf9,sschaven=mf10,schaven=mf11,ssteken=mf12,steken=mf13,\
                sboren=mf14,boren=mf15,sfrezen=mf16,frezen=mf17,sdraaien_klein=mf18,\
                draaien_klein=mf19,sdraaien_groot=mf20,draaien_groot=mf21,stappen=mf22,\
                tappen=mf23,snube_draaien=mf24,nube_draaien=mf25,snube_bewerken=mf26,\
                nube_bewerken=mf27,sknippen=mf28,knippen=mf29,skanten=mf30,kanten=mf31,\
                sstansen=mf32,stansen=mf33,slassen_co2=mf34,lassen_co2=mf35,\
                slassen_hand=mf36,lassen_hand=mf37,sverpakken=mf38,verpakken=mf39,\
                sverzinken=mf40,verzinken=mf41,smoffelen=mf42,moffelen=mf43,sschilderen=mf44,\
                schilderen=mf45,sspuiten=mf46,spuiten=mf47,sponsen=mf48,ponsen=mf49,\
                spersen=mf50,persen=mf51,sgritstralen=mf52,gritstralen=mf53,smontage=mf54,\
                montage=mf55)
            con.execute(upd)
            upd1 = update(iclusters).where(iclusters.c.iclusterID == clusternr).values(\
                lonen=iclusters.c.zagen*rppar[11][1]+iclusters.c.szagen*rppar[11][1]/50\
                +iclusters.c.schaven*rppar[12][1]+iclusters.c.sschaven*rppar[12][1]/50\
                +iclusters.c.steken*rppar[13][1]+iclusters.c.ssteken*rppar[13][1]/50\
                +iclusters.c.boren*rppar[14][1]+iclusters.c.sboren*rppar[14][1]/50\
                +iclusters.c.frezen*rppar[15][1]+iclusters.c.sfrezen*rppar[15][1]/50\
                +iclusters.c.draaien_klein*rppar[16][1]+iclusters.c.sdraaien_klein*rppar[16][1]/50\
                +iclusters.c.draaien_groot*rppar[17][1]+iclusters.c.sdraaien_groot*rppar[17][1]/50\
                +iclusters.c.tappen*rppar[18][1]+iclusters.c.stappen*rppar[18][1]/50\
                +iclusters.c.nube_draaien*rppar[19][1]+iclusters.c.snube_draaien*rppar[19][1]/50\
                +iclusters.c.nube_bewerken*rppar[20][1]+iclusters.c.snube_bewerken*rppar[20][1]/50\
                +iclusters.c.knippen*rppar[21][1]+iclusters.c.sknippen*rppar[21][1]/50\
                +iclusters.c.kanten*rppar[22][1]+iclusters.c.skanten*rppar[22][1]/50\
                +iclusters.c.stansen*rppar[23][1]+iclusters.c.sstansen*rppar[23][1]/50\
                +iclusters.c.lassen_co2*rppar[24][1]+iclusters.c.slassen_co2*rppar[24][1]/50\
                +iclusters.c.lassen_hand*rppar[25][1]+iclusters.c.slassen_hand*rppar[25][1]/50\
                +iclusters.c.verpakken*rppar[26][1]+iclusters.c.sverpakken*rppar[26][1]/50\
                +iclusters.c.verzinken*rppar[27][1]+iclusters.c.sverzinken*rppar[27][1]/50\
                +iclusters.c.moffelen*rppar[28][1]+iclusters.c.smoffelen*rppar[28][1]/50\
                +iclusters.c.schilderen*rppar[29][1]+iclusters.c.sschilderen*rppar[29][1]/50\
                +iclusters.c.spuiten*rppar[30][1]+iclusters.c.spuiten*rppar[30][1]/50\
                +iclusters.c.ponsen*rppar[31][1]+iclusters.c.sponsen*rppar[31][1]/50\
                +iclusters.c.persen*rppar[32][1]+iclusters.c.spersen*rppar[32][1]/50\
                +iclusters.c.gritstralen*rppar[33][1]+iclusters.c.sgritstralen*rppar[33][1]/50\
                +iclusters.c.montage*rppar[34][1]+iclusters.c.smontage*rppar[34][1]/50)
            con.execute(upd1)
            upd3 = update(iclusters).where(iclusters.c.iclusterID == clusternr).values(\
                         prijs = mf3+mf5+iclusters.c.lonen+iclusters.c.materieel+iclusters.c.inhuur)
            con.execute(upd3)
            invoerOK()
     
    win = MyWindow(data_list, header)
    win.exec_()
    zoeken(m_email)