from login import hoofdMenu
from PyQt5.QtWidgets import QMessageBox, QDialog
from PyQt5.QtGui import QIcon 
from sqlalchemy import (Table, Column, Integer, String, MetaData,\
                        create_engine, Float)
import time
from sqlalchemy.sql import select, insert, delete, func, and_
import datetime
import logging
logger = logging.getLogger(__name__)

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

def JN(m_email):
    logger.warning(">>> Entering JN(m_email=<redacted>)", extra={"event.action": "JN"})
    msgBox=QMessageBox()
    msgBox.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
    msgBox.setWindowTitle("Bereken Gegevens van Externe Werken")
    msgBox.setIcon(QMessageBox.Information)
    msgBox.setText("Wilt u de financiële gegevens van deze week berekenen?");
    msgBox.setStandardButtons(QMessageBox.Yes)
    logger.debug("JN(m_email=<redacted>): msgBox → %s", msgBox, extra={"event.action": "JN"})
    msgBox.addButton(QMessageBox.No)
    msgBox.setDefaultButton(QMessageBox.Yes)
    if(msgBox.exec_() == QMessageBox.Yes):
        bereken(m_email)
    else:
        hoofdMenu(m_email) 
        logger.debug("<<< Exiting JN(m_email=<redacted>)", extra={"event.action": "JN"})
        
def geenGegevens():
    logger.warning(">>> Entering geenGegevens()", extra={"event.action": "geenGegevens"})
    msgBox=QMessageBox()
    msgBox.setWindowIcon(QIcon('./images/logos/logo.jpg')) 
    msgBox.setWindowTitle("Bereken Gegevens van Externe Werken")
    msgBox.setIcon(QMessageBox.Warning)
    msgBox.setText("Nog geen gegevens aanwezig dit jaar!")
    logger.debug("geenGegevens(): msgBox → %s", msgBox, extra={"event.action": "geenGegevens"})
    msgBox.exec_()
    logger.debug("<<< Exiting geenGegevens()", extra={"event.action": "geenGegevens"})
    
def berBestaat(jrwk, m_email):
    logger.warning(">>> Entering berBestaat(jrwk=%s,m_email=<redacted>)", jrwk, extra={"event.action": "berBestaat", "logrite.jrwk": jrwk})
    class Widget(QDialog):
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            logger.warning(">>> Entering __init__(parent=%s)", parent, extra={"event.action": "__init__"})
            msg = QMessageBox()
            logger.debug("__init__(parent=%s): msg → %s", parent, msg, extra={"event.action": "__init__"})
            msg.setStyleSheet("color: black;  background-color: gainsboro")
            msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
            msg.setWindowTitle("Berekening van Externe Werken")
            msg.setIcon(QMessageBox.Warning)
            msg.setText('De rapportage van deze boekweek is aanwezig\n\nWilt u deze opnieuw berekenen?\n\nN.B. de bestaande gegegens zullen worden overschreven!')
            msg.setStandardButtons(QMessageBox.Yes)
            logger.debug("__init__(self=%s,parent=%s): msg → %s", self, parent, msg, extra={"event.action": "__init__"})
            msg.addButton(QMessageBox.No)
            msg.setDefaultButton(QMessageBox.Yes)
            if(msg.exec_() == QMessageBox.Yes):
                metadata = MetaData()
                logger.debug("__init__(parent=%s): metadata → %s", parent, metadata, extra={"event.action": "__init__"})
                resultaten = Table('resultaten', metadata,
                   Column('resID', Integer(), primary_key=True),
                   Column('boekweek', String))  
                logger.debug("__init__(parent=%s): resultaten → %s", parent, resultaten, extra={"event.action": "__init__"})
                resultaten_status = Table('resultaten_status', metadata,
                   Column('rID', Integer(), primary_key=True),
                   Column('boekweek', String))  
                logger.debug("__init__(parent=%s): resultaten_status → %s", parent, resultaten_status, extra={"event.action": "__init__"})
                engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
                logger.debug("__init__(parent=%s): engine → %s", parent, engine, extra={"event.action": "__init__"})
                con = engine.connect()
                logger.debug("__init__(parent=%s): con → %s", parent, con, extra={"event.action": "__init__"})
                seldel1 = delete(resultaten).where(resultaten.c.boekweek == jrwk)
                logger.debug("__init__(parent=%s): seldel1 → %s", parent, seldel1, extra={"event.action": "__init__"})
                con.execute(seldel1)
                seldel2 = delete(resultaten_status).where(resultaten_status.c.boekweek == jrwk)
                logger.debug("__init__(parent=%s): seldel2 → %s", parent, seldel2, extra={"event.action": "__init__"})
                con.execute(seldel2)
                logger.debug("<<< Exiting __init__(parent=%s)", parent, extra={"event.action": "__init__"})
                bereken(m_email)
    window = Widget()
    window.show()  
       
def berGelukt():
    logger.warning(">>> Entering berGelukt()", extra={"event.action": "berGelukt"})
    class Widget(QDialog):
        def __init__(self, parent=None):
            super(Widget, self).__init__(parent)
            msg = QMessageBox()
            msg.setStyleSheet("color: black;  background-color: gainsboro")
            msg.setWindowIcon(QIcon('./images/logos/logo.jpg'))
            msg.setIcon(QMessageBox.Information)
            msg.setText('De berekening voor '+jaarweek()+' is gemaakt!')
            msg.setWindowTitle('RESULTATEN')
            msg.exec_()
    window = Widget()
    window.show()    

def divBereken(row):
    logger.warning(">>> Entering divBereken(row=%s)", row, extra={"event.action": "divBereken", "logrite.row": row})
    jrwk = jaarweek()
    logger.debug("divBereken(row=%s): jrwk → %s", row, jrwk, extra={"event.action": "divBereken", "logrite.row": row})
    mstatuswk = row[12]
    metadata = MetaData()
    logger.debug("divBereken(row=%s): metadata → %s", row, metadata, extra={"event.action": "divBereken", "logrite.row": row})
    resultaten = Table('resultaten', metadata,
        Column('resID', Integer(), primary_key=True),
        Column('statusweek', String),
        Column('blonen', Float),
        Column('wlonen', Float),
        Column('bmaterialen', Float),
        Column('wmaterialen', Float),
        Column('bmaterieel', Float),
        Column('wmaterieel', Float),
        Column('binhuur', Float),
        Column('winhuur', Float),
        Column('bdiensten', Float),
        Column('wdiensten', Float),
        Column('bprojectkosten', Float),
        Column('wprojectkosten', Float),
        Column('btotaal', Float),
        Column('wtotaal', Float),
        Column('betaald_bedrag', Float),
        Column('meerminderwerk', Float),
        Column('onderhandenwerk', Float),
        Column('boekweek', String),
        Column('bruto_winst', Float),
        Column('aanneemsom', Float))
    logger.debug("divBereken(row=%s): resultaten → %s", row, resultaten, extra={"event.action": "divBereken", "logrite.row": row})
      
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("divBereken(row=%s): engine → %s", row, engine, extra={"event.action": "divBereken", "logrite.row": row})
    con = engine.connect()
    logger.debug("divBereken(row=%s): con → %s", row, con, extra={"event.action": "divBereken", "logrite.row": row})
    selres = select([resultaten]).where(and_(resultaten.c.statusweek == mstatuswk,\
                   resultaten.c.boekweek == jrwk))
    logger.debug("divBereken(row=%s): selres → %s", row, selres, extra={"event.action": "divBereken", "logrite.row": row})
    rpres = con.execute(selres).first()
    logger.debug("divBereken(row=%s): rpres → %s", row, rpres, extra={"event.action": "divBereken", "logrite.row": row})
    mstatus = row[11]
    mkosten = row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+row[17]+\
              row[18]+row[19]+row[20]
    if mstatus == 'C':
        mwinst = row[2]/3-mkosten
    elif mstatus == 'D':
        mwinst = row[2]/3-mkosten
    elif mstatus == 'E':
        mwinst = row[2]*2/3-mkosten
    elif mstatus == 'F':
        mwinst = row[2]*.8667-mkosten
    elif mstatus == 'G':
       mwinst = row[2]-mkosten
    elif mstatus == 'H':
        mwinst = row[2]+row[10]-mkosten
    else:
        mwinst = 0

    if not rpres:
        try:
            mresnr = (con.execute(select([func.max(resultaten.c.resID,\
                type_=Integer)])).scalar())
            mresnr += 1
        except:
            logger.error("Exception in divBereken(row=%s)", row, exc_info=True, extra={"event.action": "divBereken", "event.category": "process", "logrite.row": row})
            mresnr = 1
        insres = insert(resultaten).values(resID = mresnr, statusweek = mstatuswk,\
          blonen=round(row[28],2), wlonen=round(row[4],2),bmaterialen=round(row[27],2),\
          wmaterialen=round(row[3],2),bmaterieel=round(row[26],2), wmaterieel=round(row[5],2),\
          binhuur=round(row[21],2), winhuur=round(row[21],2),bprojectkosten=round(row[14]+\
          row[15]+row[16]+row[22],2),wprojectkosten=round(row[6]+row[7]+row[8]+row[9],2),\
          btotaal=round(row[2],2), wtotaal=round(row[3]+row[4]+row[5]+row[6]+row[7]+row[8]\
          +row[9]+row[17]+row[18]+row[19]+row[20],2),betaald_bedrag=round(row[13],2),\
          meerminderwerk=round(row[10],2), onderhandenwerk=round(row[3]+row[4]+row[5]+\
          row[6]+row[7]+row[8]+row[9]+row[10]+row[17]+row[18]+row[19]+row[20]-row[13],2),\
          bruto_winst = round(mwinst,2), boekweek = jrwk, aanneemsom = round(row[2],2))
        logger.debug("divBereken(row=%s): insres → %s", row, insres, extra={"event.action": "divBereken", "logrite.row": row})
        con.execute(insres)
        logger.debug("<<< Exiting divBereken(row=%s)", row, extra={"event.action": "divBereken", "logrite.row": row})

def bereken(m_email):
    logger.warning(">>> Entering bereken(m_email=<redacted>)", extra={"event.action": "bereken"})
    jrwk = jaarweek()
    logger.debug("bereken(m_email=<redacted>): jrwk → %s", jrwk, extra={"event.action": "bereken"})
    jr = jrwk[0:4]
    metadata = MetaData()
    logger.debug("bereken(m_email=<redacted>): metadata → %s", metadata, extra={"event.action": "bereken"})
    resultaten = Table('resultaten', metadata,
        Column('resID', Integer(), primary_key=True),
        Column('boekweek', String))
    logger.debug("bereken(m_email=<redacted>): resultaten → %s", resultaten, extra={"event.action": "bereken"})
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    logger.debug("bereken(m_email=<redacted>): engine → %s", engine, extra={"event.action": "bereken"})
    con = engine.connect()
    logger.debug("bereken(m_email=<redacted>): con → %s", con, extra={"event.action": "bereken"})
    selc = select([resultaten]).where(resultaten.c.boekweek == jrwk)
    logger.debug("bereken(m_email=<redacted>): selc → %s", selc, extra={"event.action": "bereken"})
    rpc = con.execute(selc).first()
    logger.debug("bereken(m_email=<redacted>): rpc → %s", rpc, extra={"event.action": "bereken"})
    if rpc:
        berBestaat(jrwk, m_email)
    metadata = MetaData()
    werken = Table('werken', metadata,
        Column('werknummerID', Integer(), primary_key=True),
        Column('werkomschrijving', String),
        Column('aanneemsom', Float),
        Column('kosten_materialen', Float),
        Column('kosten_lonen', Float),
        Column('kosten_materieel', Float),
        Column('kosten_leiding', Float),
        Column('kosten_huisv', Float),
        Column('kosten_overig', Float),
        Column('kosten_vervoer', Float),
        Column('meerminderwerk', Float),
        Column('voortgangstatus', String),
        Column('statusweek',  String),
        Column('betaald_bedrag', Float),
        Column('begr_huisv', Float),
        Column('begr_leiding', Float),
        Column('begr_overig', Float),
        Column('kosten_inhuur', Float),
        Column('beton_bvl', Float),
        Column('kabelwerk', Float),
        Column('grondverzet', Float),
        Column('begr_inhuur', Float),
        Column('begr_vervoer', Float),
        Column('begr_beton_bvl', Float),
        Column('begr_kabelwerk', Float),
        Column('begr_grondverzet', Float),
        Column('begr_materieel',Float),
        Column('begr_materialen', Float),
        Column('begr_lonen', Float),
        Column('startweek', String))
          
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    con = engine.connect()
     
    sel = select([werken]).where(werken.c.statusweek.like(jr+'%')).order_by(werken.c.statusweek)
    logger.debug("bereken(m_email=<redacted>): sel → %s", sel, extra={"event.action": "bereken"})
    if con.execute(sel).first():
        rpwerken = con.execute(sel)
    else:
        geenGegevens()
        hoofdMenu(m_email)
         
    msomA,msomB,msomC,msomD,msomE,msomF,msomG,msomH,mkosttot,mbetaald,mmeerwerk = (0,)*11
    mkostB,mkostC,mkostD,mkostE,mkostF,mkostG,mkostH = (0,)*7
    mwinstC, mwinstD, mwinstE, mwinstF, mwinstG, mwinstH = (0,)*6
    mohwC, mohwD, mohwE, mohwF, mohwG, mohwH = (0,)*6
    maantA,maantB,maantC,maantD,maantE,maantF,maantG,maantH = (0,)*8
    mbetaaldB, mbetaaldC, mbetaaldD, mbetaaldE, mbetaaldF, mbetaaldG, mbetaaldH = (0,)*7
    mmeerwB, mmeerwC, mmeerwD, mmeerwE, mmeerwF, mmeerwG, mmeerwH = (0,)*7
    for row in rpwerken:
        #mwerknr = row[0]
        #mwerkomschr = row[1]
        mktotal=row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[17]+row[18]+row[19]+row[20]
        mmeerwerk = mmeerwerk+row[10]
        mkosttot = mkosttot+mktotal
        mbetaald = mbetaald+row[13]
        mvgangst = row[11]
        if mvgangst == 'A' and row[12][0:4] == jaarweek()[0:4]:
            msomA = msomA+row[2]
            maantA = maantA+1
        elif mvgangst == 'B':
            msomB = msomB+row[2]
            mkostB = mkostB+row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+\
                row[17]+row[18]+row[19]+row[20]
            maantB = maantB+1
            mbetaaldB = mbetaaldB+row[13]
            mmeerwB = mmeerwB+row[10]
        elif mvgangst == 'C' and row[12][0:4] == jaarweek()[0:4]:
            msomC = msomC+row[2]
            mkostC = mkostC+row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+\
                row[17]+row[18]+row[19]+row[20]
            maantC = maantC+1
            mbetaaldC = mbetaaldC+row[13]
            mmeerwC = mmeerwC+row[10]
            mmeerwerk = mmeerwerk+row[10]
            mwinstC = mwinstC+row[2]/3-mkostC
            mohwC =  mohwC+mkostC-mbetaaldC
        elif mvgangst == 'D' and row[12][0:4] == jaarweek()[0:4]:
            msomD = msomD+row[2]
            mkostD = row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+\
                row[17]+row[18]+row[19]+row[20]
            mkostD += mkostD
            maantD = maantD+1
            mbetaaldD += mbetaaldD+row[13]
            mmeerwD += mmeerwD+row[10]
            mwinstD = mwinstD+row[2]/3-mkostD
            mohwD =  mohwD+mkostD-mbetaaldD
        elif mvgangst == 'E' and row[12][0:4] == jaarweek()[0:4]:
            msomE = msomE+row[2]
            mkostE = mkostE+row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+\
                row[17]+row[18]+row[19]+row[20]
            maantE = maantE+1
            mbetaaldE += mbetaaldE+row[13]
            mmeerwE += mmeerwE+row[10]
            mwinstE = mwinstE+row[2]*2/3-mkostE
            mohwE =  mohwE+mkostE-mbetaaldE
        elif mvgangst == 'F' and row[12][0:4] == jaarweek()[0:4]:
            msomF = msomF+row[2]
            mkostF = mkostF+row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+\
                row[17]+row[18]+row[19]+row[20]
            maantF = maantF+1
            mbetaaldF += mbetaaldF+row[13]
            mmeerwF += mmeerwF+row[10]
            mwinstF = mwinstF+row[2]*.8666-mkostF
            mohwF =  mohwF+mkostF-mbetaaldF
        elif mvgangst == 'G' and row[12][0:4] == jaarweek()[0:4]:
            msomG = msomG+row[2]
            mkostG = mkostG+row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+\
                row[17]+row[18]+row[19]+row[20]
            maantG = maantG+1
            mbetaaldG += mbetaaldG+row[13]
            mmeerwG += mmeerwG+row[10]
            mwinstG= mwinstG+row[2]-mkostG
            mohwG =  mohwG+mkostG-mbetaaldG
        elif mvgangst == 'H' and row[12][0:4] == jaarweek()[0:4]:
            msomH = msomH+row[2]
            mkostH = mkostH+row[3]+row[4]+row[5]+row[6]+row[7]+row[8]+row[9]+row[10]+\
                row[17]+row[18]+row[19]+row[20]
            maantH = maantH+1
            mbetaaldH += mbetaaldH+row[13]
            mmeerwH = mmeerwH+row[10]
            mwinstH = mwinstH+row[2]+mmeerwH-mkostH
            mohwH =  mohwH+mkostH-mbetaaldH
            
        divBereken(row)
   
    metadata = MetaData()      
    resultaten_status = Table('resultaten_status', metadata,
        Column('rID', Integer, primary_key=True),
        Column('status', String),
        Column('aanneemsom', Float),
        Column('kosten', Float),
        Column('aantal', Integer),
        Column('boekweek', String),
        Column('betaald', Float),
        Column('meerminderwerk', Float))
    logger.debug("bereken(m_email=<redacted>): resultaten_status → %s", resultaten_status, extra={"event.action": "bereken"})
    
    engine = create_engine('postgresql+psycopg2://postgres@localhost/bisystem')
    con = engine.connect()
    
    selr = select([resultaten_status]).where(resultaten_status.c.boekweek == jrwk)
    logger.debug("bereken(m_email=<redacted>): selr → %s", selr, extra={"event.action": "bereken"})
    rpr = con.execute(selr).first()
    logger.debug("bereken(m_email=<redacted>): rpr → %s", rpr, extra={"event.action": "bereken"})
    
    if not rpr: 
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
             type_=Integer)])).scalar())
            mrnr += 1
        except:
            logger.error("Exception in bereken(m_email=<redacted>)", exc_info=True, extra={"event.action": "bereken", "event.category": "process"})
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'A',\
            aanneemsom = round(msomA,2), aantal = maantA, boekweek = jrwk)
        logger.debug("bereken(m_email=<redacted>): insres → %s", insres, extra={"event.action": "bereken"})
        con.execute(insres)
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
              type_=Integer)])).scalar())
            mrnr += 1
        except:
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'B',\
            aanneemsom = round(msomB,2), kosten = round(mkostB,2), aantal = maantB,\
            betaald = mbetaaldB, boekweek = jrwk, meerminderwerk = mmeerwB)
        con.execute(insres)
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
               type_=Integer)])).scalar())
            mrnr += 1
        except:
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'C',\
            aanneemsom = round(msomC,2), kosten = round(mkostC,2), aantal = maantC,\
            betaald = mbetaaldC, boekweek = jrwk, meerminderwerk = mmeerwC)
        con.execute(insres)
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
              type_=Integer)])).scalar())
            mrnr += 1
        except:
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'D',\
            aanneemsom = round(msomD,2), kosten = round(mkostD,2), aantal = maantD,\
            betaald = mbetaaldD, boekweek = jrwk, meerminderwerk = mmeerwD)
        con.execute(insres)
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
               type_=Integer)])).scalar())
            mrnr += 1
        except:
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'E',\
            aanneemsom = round(msomE,2), kosten = round(mkostE,2), aantal = maantE,\
            betaald = mbetaaldE, boekweek = jrwk, meerminderwerk = mmeerwE)
        con.execute(insres)
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
              type_=Integer)])).scalar())
            mrnr += 1
        except:
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'F',\
            aanneemsom = round(msomF,2), kosten = round(mkostF,2), aantal = maantF,\
            betaald = mbetaaldF, boekweek = jrwk, meerminderwerk = mmeerwF)
        con.execute(insres)
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
               type_=Integer)])).scalar())
            mrnr += 1
        except:
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'G',\
            aanneemsom = round(msomG,2), kosten = round(mkostG,2), aantal = maantG,\
            betaald = mbetaaldG, boekweek = jrwk, meerminderwerk = mmeerwG)
        con.execute(insres)
        try:
            mrnr = (con.execute(select([func.max(resultaten_status.c.rID,\
               type_=Integer)])).scalar())
            mrnr += 1
        except:
            mrnr = 1
        insres = insert(resultaten_status).values(rID = mrnr, status = 'H',\
            aanneemsom = round(msomH,2), kosten = round(mkostH,2), aantal = maantH,\
            betaald = mbetaaldH, boekweek = jrwk, meerminderwerk = mmeerwH)
        con.execute(insres)
        berGelukt() 
        logger.debug("<<< Exiting bereken(m_email=<redacted>)", extra={"event.action": "bereken"})
        hoofdMenu(m_email)