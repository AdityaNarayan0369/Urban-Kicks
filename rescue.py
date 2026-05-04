import sqlite3

# The exact locations of your two filing cabinets
old_db_path = '/Users/aadi/Desktop/urban_kicks.db'
new_db_path = 'urban_kicks.db' # The one inside your project folder

try:
    print("Connecting to databases...")
    old_conn = sqlite3.connect(old_db_path)
    new_conn = sqlite3.connect(new_db_path)
    
    old_cursor = old_conn.cursor()
    new_cursor = new_conn.cursor()
    
    # 1. Open the Desktop database and grab ALL 77 products
    print("Extracting products from the Desktop database...")
    old_cursor.execute("SELECT id, brand, name, price, category, gender, image FROM product")
    products_to_rescue = old_cursor.fetchall()
    
    # 2. Paste them safely into your new project database
    print(f"Found {len(products_to_rescue)} products. Moving them now...")
    new_cursor.executemany(
        "INSERT INTO product (id, brand, name, price, category, gender, image) VALUES (?, ?, ?, ?, ?, ?, ?)",
        products_to_rescue
    )
    
    # 3. Save the changes!
    new_conn.commit()
    print("✅ SUCCESS! All products have been securely transferred to your new database.")
    
except Exception as e:
    print("Something went wrong:", e)
finally:
    old_conn.close()
    new_conn.close()