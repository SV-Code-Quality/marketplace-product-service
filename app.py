from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2

app = Flask(__name__)
CORS(app)

# RELIABILITY/MAINTAINABILITY ISSUE: Hardcoded connection settings (Code Duplication)
def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="marketplace",
        user="marketplace",
        password="marketplace"
    )
    return conn

@app.route('/products', methods=['GET'])
def get_products():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM products')
    products = cur.fetchall()
    cur.close()
    conn.close()
    
    result = []
    for p in products:
        result.append({
            "id": p[0],
            "name": p[1],
            "description": p[2],
            "price": float(p[3]),
            "stock": p[4]
        })
    return jsonify(result)

# MAINTAINABILITY ISSUE: Long and complex function that does too many things
# Also includes security issue (no input validation)
@app.route('/products/<int:id>', methods=['GET'])
def get_product(id):
    conn = get_db_connection()
    cur = conn.cursor()
    
    # SECURITY ISSUE: Potential for ID manipulation if not handled by framework properly
    # though here it's an int path param, let's make it worse by using a query param for something else
    
    lang = request.args.get('lang', 'en')
    
    if lang == 'en':
        # logic...
        pass
    elif lang == 'id':
        # logic...
        pass
    # ... imagine dozens of if-else here for localization
    
    cur.execute('SELECT * FROM products WHERE id = %s', (id,))
    product = cur.fetchone()
    cur.close()
    conn.close()
    
    if product:
        return jsonify({
            "id": product[0],
            "name": product[1],
            "description": product[2],
            "price": float(product[3]),
            "stock": product[4]
        })
    return jsonify({"error": "Product not found"}), 404

# SECURITY ISSUE: Open endpoint to add product without any auth/validation
@app.route('/products', methods=['POST'])
def add_product():
    data = request.get_json()
    name = data.get('name')
    price = data.get('price')
    stock = data.get('stock')
    
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)', (name, price, stock))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Product added"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
