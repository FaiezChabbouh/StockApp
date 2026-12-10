# StockApp - simple stock management
products = []  # each product: {"name": ..., "stock": ..., "threshold": ...}

USERS = {"admin": "1234"}

def login(username, password):
    if not username:
        return "Required field"
    if USERS.get(username) == password:
        return "OK"
    return "Invalid credentials"

def add_product(name, stock, threshold):
    if not name:
        return "Error: name required"
    if stock < 0:
        return "Error: stock cannot be negative"
    products.append({"name": name, "stock": stock, "threshold": threshold})
    return "Product added"

def list_products():
    if not products:
        return "No products"
    return [f'{p["name"]}: {p["stock"]}' for p in products]

def view_stock(name):
    for p in products:
        if p["name"] == name:
            if p["stock"] == 0:
                return "Out of stock"
            return p["stock"], p["threshold"]
    return "Product not found"

def remove_stock(name, qty):
    for p in products:
        if p["name"] == name:
            if qty > p["stock"]:
                return "Refused: not enough stock"
            p["stock"] -= qty
            return p["stock"]
    return "Product not found"

SESSION = {"user": None}

def logout():
    SESSION["user"] = None
    return "Redirect to login page"

def edit_product(name, new_name):
    if not new_name:
        return "Error: name required"
    for p in products:
        if p["name"] == name:
            p["name"] = new_name
            return "Product updated"
    return "Product not found"

def delete_product(name, confirm=True):
    if not confirm:
        return "Deletion cancelled"
    for p in products:
        if p["name"] == name:
            products.remove(p)
            return "Product deleted"
    return "Product not found"

def search_product(query):
    results = [p["name"] for p in products if query.lower() in p["name"].lower()]
    return results if results else "No result"

def low_stock():
    return [p["name"] for p in products if p["stock"] <= p["threshold"]]
