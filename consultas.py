import sqlite3

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

print("\nLISTA DE PRODUCTOS")
print("-" * 50)

cursor.execute("SELECT * FROM productos")

for producto in cursor.fetchall():
    print(producto)

print("\nPRODUCTOS AGOTADOS")
print("-" * 50)

cursor.execute("""
SELECT * FROM productos
WHERE cantidad = 0
""")

for producto in cursor.fetchall():
    print(producto)

print("\nPRODUCTO MÁS COSTOSO")
print("-" * 50)

cursor.execute("""
SELECT * FROM productos
ORDER BY precio DESC
LIMIT 1
""")

print(cursor.fetchone())

print("\nVALOR TOTAL DEL INVENTARIO")
print("-" * 50)

cursor.execute("""
SELECT SUM(cantidad * precio)
FROM productos
""")

print(cursor.fetchone()[0])

print("\nESTADÍSTICAS")
print("-" * 50)

cursor.execute("""
SELECT
COUNT(*),
AVG(cantidad),
AVG(precio)
FROM productos
""")

print(cursor.fetchone())

conn.close()
