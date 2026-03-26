from tkinter import *
from empleados import Eui
from clientes import Cui
from test import TEui
from tienda import Tui
from inventario import Iui
from reporte import Rui

def ui(login):
    login.destroy()
    root = Tk()
    root.geometry("500x500")
    root.title("Panel Principal")
    root.configure(bg="#ffffff")

    Label(root, text="Panel Principal", bg="#ffffff", fg="#111111",
          font=("Helvetica", 14, "bold")).place(relx=0.5, rely=0.1, anchor="center")

    InventarioBTN = Button(root, text="Abrir Inventario", command=Iui,
                           bg="#111111", fg="#ffffff", relief="flat",
                           font=("Helvetica", 10), width=20)
    InventarioBTN.place(relx=0.5, rely=0.28, anchor="center")

    TiendaBTN = Button(root, text="Abrir Tienda", command=Tui,
                       bg="#111111", fg="#ffffff", relief="flat",
                       font=("Helvetica", 10), width=20)
    TiendaBTN.place(relx=0.5, rely=0.4, anchor="center")

    ListaEmpleadosBTN = Button(root, text="Administrar Empleados", command=Eui,
                               bg="#111111", fg="#ffffff", relief="flat",
                               font=("Helvetica", 10), width=20)
    ListaEmpleadosBTN.place(relx=0.5, rely=0.52, anchor="center")

    ListaClientesBTN = Button(root, text="Administrar Clientes", command=Cui,
                              bg="#111111", fg="#ffffff", relief="flat",
                              font=("Helvetica", 10), width=20)
    ListaClientesBTN.place(relx=0.5, rely=0.64, anchor="center")

    ReporteBTN = Button(root, text="Reporte", command=Rui,
                        bg="#111111", fg="#ffffff", relief="flat",
                        font=("Helvetica", 10), width=20)
    ReporteBTN.place(relx=0.5, rely=0.76, anchor="center")

    root.mainloop()