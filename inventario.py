import sqlite3
from tkinter import *
from tkinter import ttk
from utils import conectarBD
import os
import sys

def roots(archivo):
    try:
        #getattr(sys, "frozen",False)
        Base = sys.MEIPASS
    except:
        Base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(str(Base),str(archivo))

def Iui():
    root = Tk()
    root.geometry("1000x800")
    root.title("Inventario")
    Label(root, text="Inventario").pack()

    Label(root, text="Nombre:").pack()
    NameEntry = Entry(root)
    NameEntry.pack()

    Label(root, text="Tipo:").pack()
    Tipos = ["-","Caja","MB","CPU","GPU","PS","RAM","Ventilacion","Acessorios"]
    TipoCombo =  ttk.Combobox(root, values=Tipos, state='readonly')
    TipoCombo.pack()

    Label(root, text="Cantidad:").pack()
    AmntEntry = Entry(root)
    AmntEntry.pack()

    def Insertar():
        Nombre = NameEntry.get()
        Tipo = TipoCombo.get()
        Amnt = AmntEntry.get()

        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()

        try:
            Cursor.execute("INSERT INTO Productos (Nombre,Tipo,Cantidad) values(?,?,?)",(Nombre,Tipo,Amnt))
        except sqlite3.IntegrityError:
            Cursor.execute("UPDATE Productos SET Tipo = ?, Cantidad = ? WHERE Nombre = ?",(Tipo,Amnt,Nombre))

        BD.commit()
        BD.close()
        cargarProductos()
        NameEntry.delete(0,END)
        AmntEntry.delete(0,END)
        TipoCombo.set(Tipos[0])

    sel = StringVar()

    def select(event):
        sitem = ListaProductos.focus()
        if not sitem:
            return 
        Datos = ListaProductos.item(sitem,"values")
        sel.set(Datos[0])
        NameEntry.delete(0,END)
        AmntEntry.delete(0,END)

        NameEntry.insert(0,Datos[1])
        AmntEntry.insert(0,Datos[3])
        TipoCombo.set(Datos[2])

    def borrar():
        if not sel.get():
            return
        
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()

        Cursor.execute("DELETE FROM Productos WHERE id=?",(sel.get(),))

        BD.commit()
        BD.close()
        cargarProductos()
        NameEntry.delete(0,END)
        AmntEntry.delete(0,END)
        TipoCombo.set(Tipos[0])

    def editar():
        if not sel.get():
            return
        Nombre = NameEntry.get()
        Tipo = TipoCombo.get()
        Amnt = AmntEntry.get()

        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()

        Cursor.execute("UPDATE Productos SET Nombre=?,Tipo=?,Cantidad=? WHERE id=?",(Nombre,Tipo,Amnt,sel.get()))
        BD.commit()
        BD.close()
        cargarProductos()
        NameEntry.delete(0,END)
        AmntEntry.delete(0,END)
        TipoCombo.set(Tipos[0])

    InsertarBTN = Button(root, text="Insertar", bg="blue", command=Insertar, fg="white")
    InsertarBTN.pack()

    BorrarBTN = Button(root, text="Borrar", bg="red", command=borrar, fg="white")
    BorrarBTN.pack()

    EditarBTN = Button(root, text="Editar", bg="green", command=editar, fg="white")
    EditarBTN.pack()

    def filtrar():
        Fnombre = FNameEntry.get()
        Ftipo = FTipoCombo.get()
        Famnt = FAmntEntry.get()

        consult = "SELECT id,Nombre,Tipo,Cantidad FROM Productos WHERE 1=1"
        parm = []

        if Fnombre:
            consult += " AND Nombre LIKE ?"
            parm.append("%"+Fnombre+"%")
        
        if Ftipo:
            consult += " AND Tipo LIKE ?"
            parm.append("%"+Ftipo+"%")

        if Famnt:
            consult += " AND Cantidad LIKE ?"
            parm.append("%"+Famnt+"%")

        ListaProductos.delete(*ListaProductos.get_children())

        BD,Cursor = conectarBD()

        Cursor.execute(consult,parm)
        for i in Cursor.fetchall():
            ListaProductos.insert("","end",values=i)


        BD.close()

    #limpiar filtros borrar entry,combo cargar productos
    def limpiarFiltros():
        FNameEntry.delete(0,END)
        FAmntEntry.delete(0,END)
        FTipoCombo.set(FTipos[0])
        cargarProductos()
        

    FrameFiltro = Frame(root,bg="gray")
    FrameFiltro.pack(fill=X)

    Label(FrameFiltro,text="Filtros:").pack()
    
    Label(FrameFiltro, text="Nombre:").pack()
    FNameEntry = Entry(FrameFiltro)
    FNameEntry.pack()

    Label(FrameFiltro, text="Tipo:").pack()
    FTipos = ["-","Caja","MB","CPU","GPU","PS","RAM","Ventilacion","Acessorios"]
    FTipoCombo =  ttk.Combobox(FrameFiltro, values=FTipos, state='readonly')
    FTipoCombo.pack()

    Label(FrameFiltro, text="Cantidad:").pack()
    FAmntEntry = Entry(FrameFiltro)
    FAmntEntry.pack()

    FilterBTN = Button(FrameFiltro, text="Filtrar", bg="yellow", command=filtrar, fg="black")
    FilterBTN.pack()

    LimpiarBTN = Button(FrameFiltro, text="Limpiar", bg="orange", command=limpiarFiltros, fg="black")
    LimpiarBTN.pack()

    ListaProductos = ttk.Treeview(root,columns=("id","nombre","tipo","cantidad"), show="headings")
    ListaProductos.heading("id",text="ID del Producto")
    ListaProductos.heading("nombre",text="Nombre del Producto")
    ListaProductos.heading("tipo",text="Tipo de Producto")
    ListaProductos.heading("cantidad",text="Existencias")
    ListaProductos.column("id",width=100)
    ListaProductos.column("nombre",width=100)
    ListaProductos.column("tipo",width=100)
    ListaProductos.column("cantidad",width=100)
    ListaProductos.pack(pady=20, fill=BOTH, expand=True)

    ListaProductos.bind("<<TreeviewSelect>>",select)

    def cargarProductos():

        BD,Cursor = conectarBD()

        ListaProductos.delete(*ListaProductos.get_children())

        Cursor.execute("SELECT * FROM Productos")
        for i in Cursor.fetchall():
            ListaProductos.insert("",'end',values=i)

        BD.commit()
        BD.close()

    cargarProductos()

    root.mainloop()
