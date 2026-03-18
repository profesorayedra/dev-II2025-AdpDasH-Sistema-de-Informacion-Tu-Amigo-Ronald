import sqlite3
from typing import List, Dict, Tuple, Any
import hashlib


# ==================== USUARIOS ====================

def hash_password(password: str) -> str:
    """Hashear contraseña con SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()


def init_users(db_path: str = "billing.db"):
    """Crear tabla de usuarios e insertar usuarios por defecto si no existen"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT DEFAULT 'empleado'
    )
    """)
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                    ("empleado", hash_password("empleado"), "empleado"))
        cur.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                    ("admin", hash_password("admin"), "admin"))
    conn.commit()
    conn.close()


def authenticate_user(username: str, password: str, db_path: str = "billing.db") -> Tuple[bool, str]:
    """Autenticar usuario. Devuelve (exitoso, rol)"""
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("SELECT role FROM users WHERE username = ? AND password_hash = ?",
                    (username, hash_password(password)))
        result = cur.fetchone()
        conn.close()
        return (True, result[0]) if result else (False, "")
    except Exception as e:
        print(f"Error autenticando usuario: {e}")
        return False, ""


def create_user(username: str, password: str, role: str = "empleado", db_path: str = "billing.db") -> bool:
    """Crear nuevo usuario. Devuelve True si tuvo éxito"""
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                    (username, hash_password(password), role))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False
    except Exception as e:
        print(f"Error creando usuario: {e}")
        return False


def get_all_users(db_path: str = "billing.db") -> List[Dict[str, Any]]:
    """Obtener lista de todos los usuarios"""
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("SELECT id, username, role FROM users")
        users = [{"id": r[0], "username": r[1], "role": r[2]} for r in cur.fetchall()]
        conn.close()
        return users
    except Exception as e:
        print(f"Error obteniendo usuarios: {e}")
        return []


def delete_user(username: str, db_path: str = "billing.db") -> bool:
    """Eliminar un usuario por nombre de usuario"""
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("DELETE FROM users WHERE username = ?", (username,))
        changed = cur.rowcount
        conn.commit()
        conn.close()
        return changed > 0
    except Exception as e:
        print(f"Error eliminando usuario: {e}")
        return False


def change_password(username: str, new_password: str, db_path: str = "billing.db") -> bool:
    """Cambiar contraseña de un usuario"""
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("UPDATE users SET password_hash = ? WHERE username = ?",
                    (hash_password(new_password), username))
        changed = cur.rowcount
        conn.commit()
        conn.close()
        return changed > 0
    except Exception as e:
        print(f"Error cambiando contraseña: {e}")
        return False


# ==================== INICIALIZACIÓN Y MIGRACIÓN ====================

def migrate_db(db_path: str = "billing.db"):
    """
    Migrar una DB existente añadiendo tablas y columnas que falten.
    Seguro de llamar en cualquier momento — nunca destruye datos.
    """
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    existing_tables = {row[0] for row in cur.fetchall()}

    if "ingredients" not in existing_tables:
        cur.execute("""
        CREATE TABLE ingredients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity REAL DEFAULT 0,
            unit TEXT DEFAULT 'Kilogramos',
            notes TEXT
        )
        """)

    if "recipes" not in existing_tables:
        cur.execute("""
        CREATE TABLE recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            ingredient_id INTEGER NOT NULL,
            quantity REAL NOT NULL
        )
        """)

    if "daily_sales" not in existing_tables:
        cur.execute("""
        CREATE TABLE daily_sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            client_name TEXT NOT NULL,
            products_detail TEXT,
            total REAL NOT NULL,
            invoice_number INTEGER
        )
        """)

    if "invoice_items" not in existing_tables:
        cur.execute("""
        CREATE TABLE invoice_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_number INTEGER,
            product TEXT,
            quantity INTEGER,
            price REAL,
            total REAL
        )
        """)

    if "meta" not in existing_tables:
        cur.execute("CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT)")

    if "ingredients" in existing_tables:
        cur.execute("PRAGMA table_info(ingredients)")
        ing_cols = {row[1] for row in cur.fetchall()}
        if "unit" not in ing_cols:
            cur.execute("ALTER TABLE ingredients ADD COLUMN unit TEXT DEFAULT 'Kilogramos'")
        if "notes" not in ing_cols:
            cur.execute("ALTER TABLE ingredients ADD COLUMN notes TEXT")


    conn.commit()
    conn.close()


def init_db(db_path: str = "billing.db"):
    """Crear todas las tablas si no existen + migrar DBs antiguas"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        code TEXT,
        name TEXT NOT NULL,
        category TEXT,
        purchase_price REAL DEFAULT 0,
        price REAL DEFAULT 0,
        stock INTEGER DEFAULT 0,
        location TEXT,
        supplier TEXT,
        notes TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS clients (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        rfc TEXT,
        type TEXT,
        phone TEXT,
        email TEXT,
        address TEXT,
        city TEXT,
        state TEXT,
        postal_code TEXT,
        notes TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        number INTEGER PRIMARY KEY,
        date TEXT,
        client TEXT,
        subtotal REAL,
        tax REAL,
        total REAL,
        payment_method TEXT,
        status TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS invoice_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_number INTEGER,
        product TEXT,
        quantity INTEGER,
        price REAL,
        total REAL,
        FOREIGN KEY (invoice_number) REFERENCES invoices(number)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS meta (
        key TEXT PRIMARY KEY,
        value TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS ingredients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        quantity REAL DEFAULT 0,
        unit TEXT DEFAULT 'Kilogramos',
        notes TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS recipes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER NOT NULL,
        ingredient_id INTEGER NOT NULL,
        quantity REAL NOT NULL,
        FOREIGN KEY (product_id) REFERENCES products(id),
        FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS daily_sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        client_name TEXT NOT NULL,
        products_detail TEXT,
        total REAL NOT NULL,
        invoice_number INTEGER
    )
    """)

    conn.commit()
    conn.close()

    migrate_db(db_path)
    init_users(db_path)


# ==================== ESTADO GENERAL ====================

def save_state(products: List[Dict[str, Any]], clients: List[Dict[str, Any]],
               invoices: List[Dict[str, Any]], invoice_counter: int,
               iva_rate: float = 0.16, exchange_rate: float = 350.0,
               db_path: str = "billing.db") -> None:
    """Guardar estado completo de la aplicación"""
    import time
    max_retries = 5
    for attempt in range(max_retries):
        try:
            conn = sqlite3.connect(db_path, timeout=10.0)
            cur = conn.cursor()

            cur.execute("DELETE FROM invoice_items")
            cur.execute("DELETE FROM products")
            cur.execute("DELETE FROM clients")
            cur.execute("DELETE FROM invoices")

            for p in products:
                try:    purchase_price = float(p.get("purchase_price", 0))
                except: purchase_price = 0.0
                try:    price = float(p.get("price", 0))
                except: price = 0.0
                try:    stock = int(p.get("stock", 0))
                except: stock = 0

                cur.execute(
                    "INSERT OR REPLACE INTO products "
                    "(id, code, name, category, purchase_price, price, stock, location, supplier, notes) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (p.get("id"), p.get("code", ""), p.get("name"), p.get("category", ""),
                     purchase_price, price, stock,
                     p.get("location", ""), p.get("supplier", ""), p.get("notes", ""))
                )

            for c in clients:
                cur.execute(
                    "INSERT OR REPLACE INTO clients "
                    "(id, name, rfc, type, phone, email, address, city, state, postal_code, notes) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (c.get("id"), c.get("name"), c.get("rfc", ""), c.get("type", "Público"),
                     c.get("phone", ""), c.get("email", ""), c.get("address", ""),
                     c.get("city", ""), c.get("state", ""), c.get("postal_code", ""), c.get("notes", ""))
                )

            seen = set()
            unique_invoices = []
            for inv in invoices:
                num = inv.get("number")
                if num not in seen:
                    seen.add(num)
                    unique_invoices.append(inv)

            for inv in unique_invoices:
                try:    subtotal = float(inv.get("subtotal", 0))
                except: subtotal = 0.0
                try:    tax = float(inv.get("tax", 0))
                except: tax = 0.0
                try:    total = float(inv.get("total", 0))
                except: total = 0.0

                cur.execute(
                    "INSERT OR REPLACE INTO invoices "
                    "(number, date, client, subtotal, tax, total, payment_method, status) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                    (inv.get("number"), inv.get("date"), inv.get("client"),
                     subtotal, tax, total, inv.get("payment_method", ""), inv.get("status", ""))
                )
                for item in inv.get("items", []):
                    try:    qty = int(item.get("quantity", 0))
                    except: qty = 0
                    try:    iprice = float(item.get("price", 0))
                    except: iprice = 0.0
                    try:    itotal = float(item.get("total", 0))
                    except: itotal = 0.0
                    cur.execute(
                        "INSERT INTO invoice_items (invoice_number, product, quantity, price, total) "
                        "VALUES (?, ?, ?, ?, ?)",
                        (inv.get("number"), item.get("product"), qty, iprice, itotal)
                    )

            cur.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)", ("invoice_counter", str(invoice_counter)))
            cur.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)", ("iva_rate",         str(iva_rate)))
            cur.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)", ("exchange_rate",    str(exchange_rate)))

            conn.commit()
            conn.close()
            return
        except sqlite3.OperationalError as e:
            if "database is locked" in str(e) and attempt < max_retries - 1:
                time.sleep(0.5 * (attempt + 1))
            else:
                raise


def load_state(db_path: str = "billing.db") -> Tuple[List, List, List, int, float, float]:
    """Cargar estado completo de la aplicación"""
    try:
        init_db(db_path)
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()

        cur.execute("SELECT id, code, name, category, purchase_price, price, stock, location, supplier, notes FROM products")
        products = [
            {"id": r[0], "code": r[1], "name": r[2], "category": r[3],
             "purchase_price": r[4], "price": r[5], "stock": r[6],
             "location": r[7], "supplier": r[8], "notes": r[9]}
            for r in cur.fetchall()
        ]

        cur.execute("SELECT id, name, rfc, type, phone, email, address, city, state, postal_code, notes FROM clients")
        clients = [
            {"id": r[0], "name": r[1], "rfc": r[2], "type": r[3],
             "phone": r[4], "email": r[5], "address": r[6],
             "city": r[7], "state": r[8], "postal_code": r[9], "notes": r[10]}
            for r in cur.fetchall()
        ]

        cur.execute("SELECT number, date, client, subtotal, tax, total, payment_method, status FROM invoices ORDER BY number")
        invoices = []
        for row in cur.fetchall():
            number = row[0]
            cur.execute("SELECT product, quantity, price, total FROM invoice_items WHERE invoice_number=?", (number,))
            items = [{"product": it[0], "quantity": it[1], "price": it[2], "total": it[3]} for it in cur.fetchall()]
            invoices.append({
                "number": row[0], "date": row[1], "client": row[2],
                "subtotal": row[3], "tax": row[4], "total": row[5],
                "payment_method": row[6], "status": row[7], "items": items
            })

        cur.execute("SELECT value FROM meta WHERE key='invoice_counter'")
        r = cur.fetchone(); invoice_counter = int(r[0]) if r else 1000

        cur.execute("SELECT value FROM meta WHERE key='iva_rate'")
        r = cur.fetchone(); iva_rate = float(r[0]) if r else 0.16

        cur.execute("SELECT value FROM meta WHERE key='exchange_rate'")
        r = cur.fetchone(); exchange_rate = float(r[0]) if r else 350.0

        conn.close()
        return products, clients, invoices, invoice_counter, iva_rate, exchange_rate
    except Exception as e:
        print(f"Error cargando estado: {e}")
        return [], [], [], 1000, 0.16, 350.0


# ==================== INGREDIENTES ====================

def add_ingredient(name: str, quantity: float = 0, unit: str = "Kilogramos",
                   notes: str = "", db_path: str = "billing.db") -> int:
    """Agregar un nuevo ingrediente"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO ingredients (name, quantity, unit, notes) VALUES (?, ?, ?, ?)",
        (name, quantity, unit, notes)
    )
    ingredient_id = cur.lastrowid
    conn.commit()
    conn.close()
    return ingredient_id


def get_all_ingredients(db_path: str = "billing.db") -> List[Dict[str, Any]]:
    """Obtener todos los ingredientes"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT id, name, quantity, unit, notes FROM ingredients")
    ingredients = [
        {"id": r[0], "name": r[1], "quantity": r[2], "unit": r[3], "notes": r[4]}
        for r in cur.fetchall()
    ]
    conn.close()
    return ingredients


def update_ingredient(ingredient_id: int, name: str, quantity: float, unit: str,
                      notes: str = "", db_path: str = "billing.db") -> None:
    """Actualizar datos de un ingrediente"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        "UPDATE ingredients SET name=?, quantity=?, unit=?, notes=? WHERE id=?",
        (name, quantity, unit, notes, ingredient_id)
    )
    conn.commit()
    conn.close()


def update_ingredient_quantity(ingredient_id: int, new_quantity: float, db_path: str = "billing.db") -> None:
    """Establecer cantidad exacta de un ingrediente"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("UPDATE ingredients SET quantity=? WHERE id=?", (new_quantity, ingredient_id))
    conn.commit()
    conn.close()


def add_to_ingredient_quantity(ingredient_id: int, amount: float, db_path: str = "billing.db") -> None:
    """Sumar cantidad a un ingrediente existente"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("UPDATE ingredients SET quantity = quantity + ? WHERE id=?", (amount, ingredient_id))
    conn.commit()
    conn.close()


def delete_ingredient(ingredient_id: int, db_path: str = "billing.db") -> None:
    """Eliminar un ingrediente y sus recetas asociadas"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DELETE FROM recipes WHERE ingredient_id=?", (ingredient_id,))
    cur.execute("DELETE FROM ingredients WHERE id=?", (ingredient_id,))
    conn.commit()
    conn.close()


# ==================== RECETAS ====================

def save_recipe(product_id: int, recipe_items: List[Dict[str, Any]], db_path: str = "billing.db") -> None:
    """Guardar (reemplazar) la receta completa de un producto."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DELETE FROM recipes WHERE product_id=?", (product_id,))
    for item in recipe_items:
        ing_id = item.get("ingredient_id")
        qty    = item.get("qty", item.get("quantity", 1))
        if ing_id is not None:
            cur.execute(
                "INSERT INTO recipes (product_id, ingredient_id, quantity) VALUES (?, ?, ?)",
                (product_id, ing_id, qty)
            )
    conn.commit()
    conn.close()


def get_recipe(product_id: int, db_path: str = "billing.db") -> List[Dict[str, Any]]:
    """Obtener la receta de un producto."""
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("""
            SELECT r.ingredient_id, i.name, r.quantity, i.unit
            FROM recipes r
            JOIN ingredients i ON r.ingredient_id = i.id
            WHERE r.product_id = ?
        """, (product_id,))
        recipe = [
            {"ingredient_id": row[0], "name": row[1], "quantity": row[2], "unit": row[3]}
            for row in cur.fetchall()
        ]
        conn.close()
        return recipe
    except Exception as e:
        print(f"Error obteniendo receta: {e}")
        return []


def get_product_recipe(product_id: int, db_path: str = "billing.db") -> List[Dict[str, Any]]:
    """Alias de get_recipe — compatibilidad con código antiguo"""
    return get_recipe(product_id, db_path)


def add_recipe_item(product_id: int, ingredient_id: int, quantity: float, db_path: str = "billing.db") -> None:
    """Agregar un ingrediente a la receta de un producto"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO recipes (product_id, ingredient_id, quantity) VALUES (?, ?, ?)",
        (product_id, ingredient_id, quantity)
    )
    conn.commit()
    conn.close()


def delete_recipe_item(recipe_id: int, db_path: str = "billing.db") -> None:
    """Eliminar un ingrediente de una receta por id de fila"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DELETE FROM recipes WHERE id=?", (recipe_id,))
    conn.commit()
    conn.close()


def clear_product_recipe(product_id: int, db_path: str = "billing.db") -> None:
    """Borrar toda la receta de un producto"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DELETE FROM recipes WHERE product_id=?", (product_id,))
    conn.commit()
    conn.close()


def check_ingredients_for_sale(items: list, db_path: str = "billing.db") -> list:
    """
    Verificar si hay suficientes ingredientes para una lista de ítems de venta
    ANTES de realizar el descuento.

    items: lista de dicts con {"product_id": int, "product_name": str, "quantity": int}

    Retorna lista de strings con los faltantes. Lista vacía = todo OK.
    """
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()

        # Acumular necesidades totales de ingredientes por ingredient_id
        needed_map: dict = {}   # ingredient_id -> (nombre_ingrediente, cantidad_necesaria, unidad)
        ingredient_names: dict = {}

        for item in items:
            product_id = item["product_id"]
            quantity_sold = item["quantity"]
            recipe = get_recipe(product_id, db_path)
            if not recipe:
                continue
            for r in recipe:
                ing_id = r["ingredient_id"]
                needed = r["quantity"] * quantity_sold
                if ing_id not in needed_map:
                    # Obtener nombre del ingrediente
                    cur.execute("SELECT name, unit FROM ingredients WHERE id=?", (ing_id,))
                    row = cur.fetchone()
                    ing_name = row[0] if row else f"Ingrediente #{ing_id}"
                    ing_unit = row[1] if row else ""
                    needed_map[ing_id] = [ing_name, 0.0, ing_unit]
                needed_map[ing_id][1] += needed

        faltantes = []
        for ing_id, (ing_name, total_needed, unit) in needed_map.items():
            cur.execute("SELECT quantity FROM ingredients WHERE id=?", (ing_id,))
            row = cur.fetchone()
            current = row[0] if row else 0.0
            if current < total_needed:
                faltantes.append(
                    f"{ing_name}: necesitas {total_needed:.2f} {unit}, "
                    f"disponible {current:.2f} {unit}"
                )

        conn.close()
        return faltantes
    except Exception as e:
        print(f"Error verificando ingredientes: {e}")
        return []


def deduct_ingredients_from_sale(product_id: int, quantity_sold: int, db_path: str = "billing.db") -> bool:
    """
    Descontar ingredientes al vender un producto.
    Se asume que check_ingredients_for_sale ya validó la disponibilidad.
    Nunca deja stock negativo.
    """
    try:
        recipe = get_recipe(product_id, db_path)
        if not recipe:
            return True

        conn = sqlite3.connect(db_path)
        cur = conn.cursor()

        for item in recipe:
            needed = item["quantity"] * quantity_sold
            cur.execute("SELECT quantity FROM ingredients WHERE id=?", (item["ingredient_id"],))
            row = cur.fetchone()
            if row is None:
                continue
            current = row[0]
            # Nunca dejar en negativo
            new_qty = max(0.0, current - needed)
            cur.execute("UPDATE ingredients SET quantity=? WHERE id=?", (new_qty, item["ingredient_id"]))

        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error descontando ingredientes: {e}")
        return False


# ==================== VENTAS DIARIAS ====================

def add_daily_sale(date: str, time: str, client_name: str, products_detail: str,
                   total: float, invoice_number: int = None, db_path: str = "billing.db") -> None:
    """Registrar una venta en el historial diario"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO daily_sales (date, time, client_name, products_detail, total, invoice_number) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (date, time, client_name, products_detail, total, invoice_number)
    )
    conn.commit()
    conn.close()


def get_sales_by_date(date: str, db_path: str = "billing.db") -> List[Dict[str, Any]]:
    """Obtener ventas de una fecha específica"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        "SELECT id, time, client_name, products_detail, total, invoice_number "
        "FROM daily_sales WHERE date=? ORDER BY time",
        (date,)
    )
    sales = [
        {"id": r[0], "time": r[1], "client_name": r[2],
         "products_detail": r[3], "total": r[4], "invoice_number": r[5]}
        for r in cur.fetchall()
    ]
    conn.close()
    return sales


def get_all_sales_dates(db_path: str = "billing.db") -> List[str]:
    """Obtener todas las fechas con ventas registradas"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT date FROM daily_sales ORDER BY date DESC")
    dates = [row[0] for row in cur.fetchall()]
    conn.close()
    return dates


def get_daily_total(date: str, db_path: str = "billing.db") -> float:
    """Total de ventas de un día"""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT SUM(total) FROM daily_sales WHERE date=?", (date,))
    result = cur.fetchone()[0]
    conn.close()
    return result if result else 0.0
