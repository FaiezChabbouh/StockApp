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
