import sqlite3
from tkinter import *
import os
import sys

def roots(archivo):
    try:
        #getattr(sys, "frozen",False)
        Base = sys.MEIPASS
    except:
        Base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(str(Base),str(archivo))

def conectarBD():
    BD = sqlite3.connect(roots("NT.bd"))
    Cursor = BD.cursor()
    return BD,Cursor

def cerrarBD():
    BD.commit()
    BD.close()
