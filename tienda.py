import sqlite3
from tkinter import *
from tkinter import ttk
from utils import conectarBD

def Tui():
    root = Tk()
    root.geometry("800x900")
    root.title("Tienda")
    root.configure(bg="#ffffff")

    Label(root, text="Tienda", bg="#ffffff", fg="#111111",
          font=("Helvetica", 14, "bold")).place(relx=0.5, rely=0.02, anchor="center")

    ListaProductos = ttk.Treeview(root, columns=("id","nombre","tipo","cantidad"), show="headings", height=10)
    ListaProductos.heading("id", text="ID del Producto")
    ListaProductos.heading("nombre", text="Nombre del Producto")
    ListaProductos.heading("tipo", text="Tipo de Producto")
    ListaProductos.heading("cantidad", text="Existencias")
    ListaProductos.column("id", width=100)
    ListaProductos.column("nombre", width=200)
    ListaProductos.column("tipo", width=150)
    ListaProductos.column("cantidad", width=100)
    ListaProductos.place(relx=0.5, rely=0.18, anchor="center", width=700, height=220)

    def agregarCarrito(event):
        Select = ListaProductos.focus()
        if not Select:
            return
        Datos = ListaProductos.item(Select, "values")
        nombre = Datos[1]
        tipo = Datos[2]
        cantidad = int(Datos[3])

        usrCan = CantidadEntry.get()
        if not usrCan.isdigit():
            return

        usrCan = int(usrCan)

        if usrCan <= 0:
            return

        agregados = 0
        index = None

        for i in range(Carrito.size()):
            item = Carrito.get(i)
            n, t, c = item.split("-")
            if n == nombre and t == tipo:
                agregados = int(c)
                index = i
                break

        total = agregados + usrCan
        if total > cantidad:
            print("No hay suficientes existencias")
            return

        if index is not None:
            Carrito.delete(index)
            Carrito.insert(index, f"{nombre}-{tipo}-{total}")
        else:
            Carrito.insert(END, f"{nombre}-{tipo}-{usrCan}")

        CantidadEntry.delete(0, END)

    ListaProductos.bind("<Double-1>", agregarCarrito)

    def comprar():
        if Carrito.size() == 0:
            print("No hay elementos en el carrito")
            return

        Pedido = {}

        for i in range(Carrito.size()):
            item = Carrito.get(i)
            n, t, c = item.split("-")
            c = int(c)
            if n not in Pedido:
                Pedido[n] = c
            else:
                Pedido[n] += c

        print(Pedido)

        BD, Cursor = conectarBD()

        for n, c in Pedido.items():
            Cursor.execute("SELECT Cantidad FROM Productos WHERE Nombre =?", (n,))
            Factura = Cursor.fetchone()

            if Factura is None:
                print("No hay producto")
                BD.close()
                return

            exist = Factura[0]

            if c > exist:
                print("No hay suficiente producto")
                BD.close()
                return

        for n, c in Pedido.items():
            Cursor.execute("UPDATE Productos SET Cantidad = Cantidad - ? WHERE Nombre = ?", (c, n))

        BD.commit()
        BD.close()

        print(c, n)
        Carrito.delete(0, END)
        cargarProductos()

    Label(root, text="Carrito", bg="#ffffff", fg="#111111",
          font=("Helvetica", 12, "bold")).place(relx=0.5, rely=0.37, anchor="center")

    Label(root, text="Cantidad:", bg="#ffffff", fg="#111111",
          font=("Helvetica", 10)).place(relx=0.5, rely=0.44, anchor="center")

    CantidadEntry = Entry(root, bg="#f0f0f0", fg="#111111",
                          insertbackground="#111111", relief="flat", font=("Helvetica", 11), width=20)
    CantidadEntry.place(relx=0.5, rely=0.5, anchor="center")

    CancelarBTN = Button(root, text="Cancelar", bg="#111111", fg="#ffffff", relief="flat",
                         font=("Helvetica", 10), width=12)
    CancelarBTN.place(relx=0.35, rely=0.57, anchor="center")

    ComprarBTN = Button(root, text="Comprar", bg="#111111", fg="#ffffff", relief="flat",
                        font=("Helvetica", 10), width=12, command=comprar)
    ComprarBTN.place(relx=0.65, rely=0.57, anchor="center")

    Carrito = Listbox(root, height=12, width=80,
                      bg="#f0f0f0", fg="#111111", relief="flat",
                      selectbackground="#111111", selectforeground="#ffffff")
    Carrito.place(relx=0.5, rely=0.77, anchor="center")

    def cargarProductos():
        BD, Cursor = conectarBD()
        ListaProductos.delete(*ListaProductos.get_children())
        Cursor.execute("SELECT * FROM Productos")
        for i in Cursor.fetchall():
            ListaProductos.insert("", "end", values=i)
        BD.commit()
        BD.close()

    cargarProductos()

    root.mainloop()
