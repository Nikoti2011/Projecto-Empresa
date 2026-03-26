import sqlite3
from tkinter import *
from tkinter import ttk
import os
import sys


def roots(archivo):
    try:
        #getattr(sys, "frozen",False)
        Base = sys.MEIPASS
    except:
        Base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(str(Base),str(archivo))

def Cui():
    root = Tk()
    root.geometry("500x600")
    root.title("Panel de Clientes")
    root.configure(bg="#ffffff")

    Label(root, text="Panel de Clientes", bg="#ffffff", fg="#111111",
          font=("Helvetica", 14, "bold")).place(relx=0.5, rely=0.04, anchor="center")

    Label(root, text="Nombre:", bg="#ffffff", fg="#111111",
          font=("Helvetica", 10)).place(relx=0.5, rely=0.11, anchor="center")

    NameEntry = Entry(root, bg="#f0f0f0", fg="#111111", insertbackground="#111111",
                      relief="flat", font=("Helvetica", 11), width=22)
    NameEntry.place(relx=0.5, rely=0.17, anchor="center")

    Label(root, text="Estado:", bg="#ffffff", fg="#111111",
          font=("Helvetica", 10)).place(relx=0.5, rely=0.24, anchor="center")

    Estados = ["-","Comprobando","Venta fallida","Venta completada","Procesando"]
    EstadoCombo = ttk.Combobox(root, values=Estados, state="readonly", width=20)
    EstadoCombo.place(relx=0.5, rely=0.3, anchor="center")

    def Insertar():
        Nombre = NameEntry.get()
        Estado = EstadoCombo.get()
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        try:
            Cursor.execute("INSERT INTO Clientes (Nombre,Estado) values(?,?)", (Nombre, Estado))
        except sqlite3.IntegrityError:
            Cursor.execute("UPDATE Clientes SET Estado = ? WHERE Nombre = ?", (Estado, Nombre))
        BD.commit()
        BD.close()
        cargarClientes()
        NameEntry.delete(0, END)
        EstadoCombo.set(Estados[0])

    def cargarClientes():
        ListaClientes.delete(*ListaClientes.get_children())
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        Cursor.execute("SELECT * FROM Clientes")
        for i in Cursor.fetchall():
            ListaClientes.insert("", "end", values=i)
        BD.commit()
        BD.close()

    sel = StringVar()

    def select(event):
        sitem = ListaClientes.focus()
        if not sitem:
            return
        Datos = ListaClientes.item(sitem, "values")
        sel.set(Datos[0])
        NameEntry.delete(0, END)
        NameEntry.insert(0, Datos[1])
        EstadoCombo.set(Datos[2])

    def borrar():
        if not sel.get():
            return
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        Cursor.execute("DELETE FROM Clientes WHERE id=?", (sel.get(),))
        BD.commit()
        BD.close()
        cargarClientes()
        NameEntry.delete(0, END)
        EstadoCombo.set(Estados[0])

    def editar():
        if not sel.get():
            return
        Nombre = NameEntry.get()
        Estado = EstadoCombo.get()
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        Cursor.execute("UPDATE Clientes SET Nombre=?,Estado=? WHERE id=?", (Nombre, Estado, sel.get()))
        BD.commit()
        BD.close()
        cargarClientes()
        NameEntry.delete(0, END)
        EstadoCombo.set(Estados[0])

    InsertarBTN = Button(root, text="Insertar", bg="#111111", fg="#ffffff",
                         relief="flat", font=("Helvetica", 10), width=10, command=Insertar)
    InsertarBTN.place(relx=0.25, rely=0.38, anchor="center")

    BorrarBTN = Button(root, text="Borrar", bg="#111111", fg="#ffffff",
                       relief="flat", font=("Helvetica", 10), width=10, command=borrar)
    BorrarBTN.place(relx=0.5, rely=0.38, anchor="center")

    EditarBTN = Button(root, text="Editar", bg="#111111", fg="#ffffff",
                       relief="flat", font=("Helvetica", 10), width=10, command=editar)
    EditarBTN.place(relx=0.75, rely=0.38, anchor="center")

    ListaClientes = ttk.Treeview(root, columns=("id","nombre","Estado"), show="headings", height=10)
    ListaClientes.heading("id", text="ID de cliente")
    ListaClientes.heading("nombre", text="Nombre de cliente")
    ListaClientes.heading("Estado", text="Estado de cliente")
    ListaClientes.column("id", width=100)
    ListaClientes.column("nombre", width=150)
    ListaClientes.column("Estado", width=150)
    ListaClientes.place(relx=0.5, rely=0.7, anchor="center", width=460, height=250)

    ListaClientes.bind("<<TreeviewSelect>>", select)

    cargarClientes()
    root.mainloop()
