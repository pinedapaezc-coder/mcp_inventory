import sqlite3

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("""
DELETE FROM productos
WHERE id = 15
""")

conn.commit()

print("Producto eliminado correctamente")

conn.close()