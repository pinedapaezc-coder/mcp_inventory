import sqlite3

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("""
UPDATE productos
SET cantidad = 20
WHERE id = 1
""")

conn.commit()

print("Producto actualizado correctamente")

conn.close()
