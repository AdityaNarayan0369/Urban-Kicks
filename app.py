from flask_admin import Admin, AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from markupsafe import Markup
import json
from flask import Flask, jsonify, request, Response
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
import os

app = Flask(__name__)
app.secret_key = "super_secret_urban_kicks_key"
# Explicitly allow all origins for any route that starts with /api/
CORS(app, resources={r"/api/*": {"origins": "*"}})
bcrypt = Bcrypt(app)

# Configure the SQLite database
basedir = os.path.abspath(os.path.dirname(__name__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'urban_kicks.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    # --- NEW SECURITY COLUMN ---
    security_answer = db.Column(db.String(100), nullable=False)

# Define the Product Model (Table)
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    brand = db.Column(db.String(100), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(50), nullable=False)
    image = db.Column(db.String(300), nullable=False)

    # Helper method to convert the object into a dictionary
    def to_dict(self):
        return {
            "id": self.id,
            "brand": self.brand,
            "name": self.name,
            "price": self.price,
            "category": self.category,
            "gender": self.gender,
            "image": self.image
        }

# Define the Order Model (Table)
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False) # To know who placed it
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="Pending")
    items = db.Column(db.Text, nullable=False) # Store cart items as a JSON string

@app.route('/api/products', methods=['GET'])
def get_products():
    # Fetch all products from the database
    all_products = Product.query.all()
    
    # Convert the list of database objects into a list of dictionaries
    products_list = [product.to_dict() for product in all_products]
    
    # Send the data back as JSON
    return jsonify(products_list)
    
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    security_answer = data.get('security_answer')

    # --- SAFETY NET ---
    if not username or not password or not security_answer:
        return jsonify({"message": "Missing required fields!"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"message": "Username already exists!"}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    
    # Now it is safe to use .lower()
    new_user = User(username=username, password_hash=hashed_password, security_answer=security_answer.lower())
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "Registration successful!"}), 201


@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # Find the user by username
    user = User.query.filter_by(username=username).first()

    # Check if user exists and password matches
    if user and bcrypt.check_password_hash(user.password_hash, password):
        # In a production app, you would return a JWT token here.
        # For now, returning a success message is perfect.
        return jsonify({"message": "Login successful!", "username": user.username}), 200
    else:
        return jsonify({"message": "Invalid username or password"}), 401

# --- ROUTE TO RESET PASSWORD ---
@app.route('/api/reset-password', methods=['POST'])
def reset_password():
    data = request.get_json()
    username = data.get('username')
    new_password = data.get('new_password')

    # 1. Check if the user actually exists in the database
    user = User.query.filter_by(username=username).first()
    if not user:
        return jsonify({"message": "User not found! Please check your username."}), 404

    # 2. Hash the new password for security
    hashed_password = bcrypt.generate_password_hash(new_password).decode('utf-8')
    
    # 3. Update the database and save
    user.password_hash = hashed_password
    db.session.commit()

    return jsonify({"message": "Password updated successfully! You can now log in."}), 200
@app.route('/api/checkout', methods=['POST'])
def checkout():
    data = request.get_json()
    cart_items = data.get('cart')
    total_price = data.get('total')
    username = data.get('username')

    if not cart_items or len(cart_items) == 0:
        return jsonify({"message": "Cart is empty!"}), 400

    # Create a new order and save it to the database
    new_order = Order(
        username=username,
        total_amount=total_price,
        status="Placed",
        items=json.dumps(cart_items) 
    )
    db.session.add(new_order)
    db.session.commit()

    # THIS IS THE MISSING PART FLASK WAS LOOKING FOR:
    return jsonify({
        "message": "Order placed successfully!", 
        "order_id": new_order.id
    }), 201

# --- ROUTE TO FETCH ORDERS ---
@app.route('/api/orders/<username>', methods=['GET'])
def get_orders(username):
    # Find all orders for this specific user
    user_orders = Order.query.filter_by(username=username).all()
    
    orders_list = []
    for order in user_orders:
        orders_list.append({
            "id": order.id,
            "total_amount": order.total_amount,
            "status": order.status,
            # Turn the string back into a list of items
            "items": json.loads(order.items) 
        })
        
    return jsonify(orders_list), 200

# --- ROUTE TO CANCEL/DELETE ORDERS ---
@app.route('/api/orders/<int:order_id>', methods=['DELETE'])
def cancel_order(order_id):
    order_to_delete = Order.query.get(order_id)
    
    if order_to_delete:
        db.session.delete(order_to_delete)
        db.session.commit()
        return jsonify({"message": "Order cancelled successfully!"}), 200
    else:
        return jsonify({"message": "Order not found"}), 404

# --- GLOBAL SECURITY BARRICADE ---
@app.before_request
def restrict_admin_panel():
    # If anyone tries to visit ANY URL starting with /admin...
    if request.path.startswith('/admin'):
        auth = request.authorization
        # ...Check if they have the exact username and password
        if not auth or not (auth.username == 'admin' and auth.password == 'secret123'):
            # Kick them out and trigger the browser's native login popup!
            return Response('Unauthorized Access. Please log in as Admin.', 401, 
                            {'WWW-Authenticate': 'Basic realm="Urban Kicks Admin Login Required"'})

# --- UPGRADED FLASK-ADMIN DASHBOARD ---
app.config['FLASK_ADMIN_SWATCH'] = 'flatly' 

# Custom Order Formatting
class OrderView(ModelView):
    # --- BONUS FEATURES ---
    can_export = True  
    column_searchable_list = ['username']  
    column_filters = ['status'] 
    
    column_list = ('id', 'username', 'total_amount', 'status', 'items')
    
    def _format_items(view, context, model, name):
        try:
            items_array = json.loads(model.items)
            clean_html = ""
            for item in items_array:
                clean_html += f"&bull; {item['quantity']}x {item['name']} <br>"
            return Markup(clean_html)
        except:
            return "No items"

    column_formatters = {
        'items': _format_items
    }

# Create the admin panel
# --- CUSTOM HOME PAGE DASHBOARD ---
class HomeView(AdminIndexView):
    @expose('/')
    def index(self):
        # Calculate the business stats for the home page cards
        total_users = User.query.count()
        total_products = Product.query.count()
        total_orders = Order.query.count()
        
        # Calculate total revenue using standard Python math
        all_orders = Order.query.all()
        total_revenue = sum(order.total_amount for order in all_orders)

        # Send the stats to your brand new HTML file
        return self.render('admin_index.html', 
                           users=total_users, 
                           products=total_products, 
                           orders=total_orders, 
                           revenue=round(total_revenue, 2))

# Create the admin panel and tell it to use our new Custom Dashboard
admin = Admin(app, name='Urban Kicks Admin', template_mode='bootstrap4', index_view=HomeView(name='Dashboard'))

# Manage the database tables
admin.add_view(ModelView(User, db.session))
admin.add_view(ModelView(Product, db.session))
admin.add_view(OrderView(Order, db.session))

# --- BUILD THE DATABASE TABLES AUTOMATICALLY ---
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, port=5001)