from reportlab.pdfgen import canvas
import os
from datetime import datetime
import sqlite3
import os
import sys

def roots(archivo):
    try:
        #getattr(sys, "frozen",False)
        Base = sys.MEIPASS
    except:
        Base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(str(Base),str(archivo))



def Rui():
    p = 1
    def Footer(canva,num):
        canva.setFont("Helvetica",8)
        canva.drawString(30,30,str(num))

    BD = sqlite3.connect(roots("NT.bd"))
    Cursor = BD.cursor()

    Cursor.execute("SELECT Nombre,Tipo,Cantidad FROM Productos")
    Datos = Cursor.fetchall()

    BD.close()

    fecha = datetime.now().strftime("%y_%m_%d - %H-%M-%S")
    builtname = "reporte " + fecha

    canva = canvas.Canvas(builtname + ".pdf")
    y = 760
    canva.setFont("Helvetica",24)
    canva.drawString(30,y,f"Reporte inventario")
    y = y - 30
    canva.line(30, y, 550, y)
    y = y - 30
    canva.setFont("Helvetica",12)
    canva.drawString(30,y,"Nombre:")
    canva.line(120, y+30,120,y-15)

    canva.drawString(200,y,"Tipo:")
    canva.line(320, y+30,320,y-15)

    canva.drawString(400,y,"Cantidad:")

    y = y - 15
    canva.line(30, y, 550, y)
    y = y - 15
    for n,t,c in Datos:
        canva.drawString(30,y,n)
        canva.drawString(200,y,t)
        canva.drawString(400,y,str(c))
        y-=15
        if y < 400:
            Footer(canva,p)
            canva.showPage()
            p+=1
            y = 800
            canva.setFont("Helvetica",12)

    

    #canva.drawString(30,y,f"Nombre:{Datos[0]}, Tipo:{Datos[1]}, Cantidad:{Datos[2]}")
    Footer(canva,p)
    canva.save()
    print("Reporte Generado")