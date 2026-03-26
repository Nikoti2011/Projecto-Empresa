import sqlite3
import hashlib
from panelp import ui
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

def convertIntoHash(p):
    return hashlib.sha256(p.encode()).hexdigest()

def conectWithSchema():
    BD = sqlite3.connect(roots("NT.bd"))
    Cursor = BD.cursor()
    """with open("schema.sql","r",encoding="utf-8") as archivo:
        SQL_Script = archivo.read()
        Cursor.executescript(SQL_Script)
        """
    Cursor.execute("SELECT * FROM Usuarios WHERE User = 'Admin'")
    if Cursor.fetchone() is None:
        Admin_Pw = convertIntoHash("2011")
        Cursor.execute("INSERT INTO Usuarios (User,Pw) VALUES (?,?)", ("Admin",Admin_Pw))
    BD.commit()
    BD.close()

conectWithSchema()

def validarLog():
    User = UserEntry.get()
    Pw = PwEntry.get()
    Hash = convertIntoHash(Pw)
    BD = sqlite3.connect(roots("NT.bd"))
    Cursor = BD.cursor()
    Cursor.execute("SELECT * FROM Usuarios WHERE User = ? AND Pw = ?", (User,Hash))
    Data = Cursor.fetchone()
    BD.close()
    if Data:
        ui(root)
    else:
        ResultLabel.config(text="Contraseña o Usuario Incorrecto")

root = Tk()
root.geometry("500x500")
root.title("NT Login")
root.configure(bg="#ffffff")

UserLabel = Label(root, text="Usuario", bg="#ffffff", fg="#111111", font=("Helvetica", 10))
UserLabel.place(relx=0.5, rely=0.3, anchor="center")

UserEntry = Entry(root, bg="#f0f0f0", fg="#111111", insertbackground="#111111",
                  relief="flat", font=("Helvetica", 11), width=22)
UserEntry.place(relx=0.5, rely=0.38, anchor="center")

PwLabel = Label(root, text="Contraseña", bg="#ffffff", fg="#111111", font=("Helvetica", 10))
PwLabel.place(relx=0.5, rely=0.47, anchor="center")

PwEntry = Entry(root, show="#", bg="#f0f0f0", fg="#111111", insertbackground="#111111",
                relief="flat", font=("Helvetica", 11), width=22)
PwEntry.place(relx=0.5, rely=0.55, anchor="center")

ResultLabel = Label(root, text="", bg="#ffffff", fg="#cc0000", font=("Helvetica", 9))
ResultLabel.place(relx=0.5, rely=0.63, anchor="center")

LoginBtn = Button(root, text="Login", command=validarLog,
                  bg="#111111", fg="#ffffff", relief="flat",
                  font=("Helvetica", 10), width=18)
LoginBtn.place(relx=0.5, rely=0.71, anchor="center")

root.mainloop()