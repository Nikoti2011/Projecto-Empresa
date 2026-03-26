    CREATE TABLE IF NOT EXISTS Usuarios (
        id PRIMARY KEY,
        User TEXT NOT NULL UNIQUE,
        Pw TEXT NOT NULL
    );

    CREATE TABLE IF NOT EXISTS Empleados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre TEXT NOT NULL UNIQUE,
        Puesto TEXT NOT NULL
    );

    CREATE TABLE IF NOT EXISTS Clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre TEXT NOT NULL UNIQUE,
        Estado TEXT NOT NULL
    );

    CREATE TABLE IF NOT EXISTS Productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre TEXT NOT NULL UNIQUE,
        Tipo TEXT NOT NULL,
        Cantidad INTEGER NOT NULL
    );