import sqlite3

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

productos = [
    ("Laptop HP", "Tecnologia", 10, 2500),
    ("Mouse Logitech", "Tecnologia", 25, 80),
    ("Monitor Samsung", "Tecnologia", 8, 900),
    ("Teclado Mecanico", "Tecnologia", 0, 250),
    ("Disco SSD", "Tecnologia", 15, 320)
]

cursor.executemany(
    """
    INSERT INTO productos
    (nombre, categoria, cantidad, precio)
    VALUES (?, ?, ?, ?)
    """,
    productos
)

conn.commit()

print("5 productos agregados correctamente")

conn.close()