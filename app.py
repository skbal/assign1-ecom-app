from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key'

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return render_template('index.html', products=products)

@app.route('/product/<int:product_id>')
def product(product_id):
    conn = get_db_connection()
    product = conn.execute('SELECT * FROM products WHERE id = ?', (product_id,)).fetchone()
    conn.close()
    return render_template('product.html', product=product)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    quantity = int(request.form.get('quantity', 1))
    if 'cart' not in session:
        session['cart'] = {}
    cart = session['cart']
    cart = {int(k): int(v) for k, v in cart.items()}
    if product_id in cart:
        cart[product_id] += quantity
    else:
        cart[product_id] = quantity
    session['cart'] = cart
    return redirect(url_for('index'))

@app.route('/cart')
def cart():
    conn = get_db_connection()
    cart_items = []
    cart = session.get('cart', {})
    cart_total = 0
    for pid, qty in cart.items():
        product = conn.execute('SELECT * FROM products WHERE id = ?', (pid,)).fetchone()
        if product is None:
            continue
        item_total = product['price'] * qty
        cart_total += item_total
        cart_items.append({
            'product': product,
            'quantity': qty,
            'item_total': item_total
        })
    conn.close()
    return render_template('cart.html', cart_items=cart_items, cart_total=cart_total)

if __name__ == '__main__':
    app.run(debug=True)
