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

def Eui():
    root = Tk()
    root.geometry("500x600")
    root.title("Panel de Empleados")
    root.configure(bg="#ffffff")

    Label(root, text="Panel de Empleados", bg="#ffffff", fg="#111111",
          font=("Helvetica", 14, "bold")).place(relx=0.5, rely=0.04, anchor="center")

    Label(root, text="Nombre:", bg="#ffffff", fg="#111111",
          font=("Helvetica", 10)).place(relx=0.5, rely=0.11, anchor="center")

    NameEntry = Entry(root, bg="#f0f0f0", fg="#111111", insertbackground="#111111",
                      relief="flat", font=("Helvetica", 11), width=22)
    NameEntry.place(relx=0.5, rely=0.17, anchor="center")

    Label(root, text="Puesto:", bg="#ffffff", fg="#111111",
          font=("Helvetica", 10)).place(relx=0.5, rely=0.24, anchor="center")

    Puestos = ["-","Manager","Vendedor","Recursos Humanos","Sistemas","Almacenaje"]
    PuestoCombo = ttk.Combobox(root, values=Puestos, state="readonly", width=20)
    PuestoCombo.place(relx=0.5, rely=0.3, anchor="center")

    def Insertar():
        Nombre = NameEntry.get()
        Puesto = PuestoCombo.get()
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        try:
            Cursor.execute("INSERT INTO Empleados (Nombre,Puesto) values(?,?)", (Nombre, Puesto))
        except sqlite3.IntegrityError:
            Cursor.execute("UPDATE Empleados SET Puesto = ? WHERE Nombre = ?", (Puesto, Nombre))
        BD.commit()
        BD.close()
        cargarEmpleados()
        NameEntry.delete(0, END)
        PuestoCombo.set(Puestos[0])

    def cargarEmpleados():
        ListaEmpleados.delete(*ListaEmpleados.get_children())
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        Cursor.execute("SELECT * FROM Empleados")
        for i in Cursor.fetchall():
            ListaEmpleados.insert("", "end", values=i)
        BD.commit()
        BD.close()

    sel = StringVar()

    def select(event):
        sitem = ListaEmpleados.focus()
        if not sitem:
            return
        Datos = ListaEmpleados.item(sitem, "values")
        sel.set(Datos[0])
        NameEntry.delete(0, END)
        NameEntry.insert(0, Datos[1])
        PuestoCombo.set(Datos[2])

    def borrar():
        if not sel.get():
            return
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        Cursor.execute("DELETE FROM Empleados WHERE id=?", (sel.get(),))
        BD.commit()
        BD.close()
        cargarEmpleados()
        NameEntry.delete(0, END)
        PuestoCombo.set(Puestos[0])

    def editar():
        if not sel.get():
            return
        Nombre = NameEntry.get()
        Puesto = PuestoCombo.get()
        BD = sqlite3.connect(roots("NT.bd"))
        Cursor = BD.cursor()
        Cursor.execute("UPDATE Empleados SET Nombre=?,Puesto=? WHERE id=?", (Nombre, Puesto, sel.get()))
        BD.commit()
        BD.close()
        cargarEmpleados()
        NameEntry.delete(0, END)
        PuestoCombo.set(Puestos[0])

    InsertarBTN = Button(root, text="Insertar", bg="#111111", fg="#ffffff",
                         relief="flat", font=("Helvetica", 10), width=10, command=Insertar)
    InsertarBTN.place(relx=0.25, rely=0.38, anchor="center")

    BorrarBTN = Button(root, text="Borrar", bg="#111111", fg="#ffffff",
                       relief="flat", font=("Helvetica", 10), width=10, command=borrar)
    BorrarBTN.place(relx=0.5, rely=0.38, anchor="center")

    EditarBTN = Button(root, text="Editar", bg="#111111", fg="#ffffff",
                       relief="flat", font=("Helvetica", 10), width=10, command=editar)
    EditarBTN.place(relx=0.75, rely=0.38, anchor="center")

    ListaEmpleados = ttk.Treeview(root, columns=("id","nombre","puesto"), show="headings", height=10)
    ListaEmpleados.heading("id", text="ID de empleado")
    ListaEmpleados.heading("nombre", text="Nombre de empleado")
    ListaEmpleados.heading("puesto", text="Puesto de empleado")
    ListaEmpleados.column("id", width=100)
    ListaEmpleados.column("nombre", width=150)
    ListaEmpleados.column("puesto", width=150)
    ListaEmpleados.place(relx=0.5, rely=0.7, anchor="center", width=460, height=250)

    ListaEmpleados.bind("<<TreeviewSelect>>", select)

    cargarEmpleados()
    root.mainloop()