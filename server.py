from mcp.server.fastmcp import FastMCP
import sqlite3
from database import init_db, DB_NAME

# Crear base de datos
init_db()

# Crear servidor MCP
mcp = FastMCP("InventarioDB")

def get_connection():
    return sqlite3.connect(DB_NAME)

# ==========================
# CREAR PRODUCTO
# ==========================
@mcp.tool()
def crear_producto(nombre: str, categoria: str, cantidad: int, precio: float) -> str:

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO productos
        (nombre, categoria, cantidad, precio)
        VALUES (?, ?, ?, ?)
        """,
        (nombre, categoria, cantidad, precio)
    )

    conn.commit()
    conn.close()

    return "Producto creado exitosamente"


# ==========================
# LISTAR PRODUCTOS
# ==========================
@mcp.tool()
def listar_productos():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos")

    productos = cursor.fetchall()

    conn.close()

    return productos


if __name__ == "__main__":
    print("Servidor MCP listo")


