from flask import Flask, render_template, request, redirect, url_for, flash, session
from functools import wraps
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Database helper function
def get_db():
    conn = sqlite3.connect('instance/realestate.db')
    conn.row_factory = sqlite3.Row
    return conn

# Login decorator
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access the admin panel', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

# Routes
@app.route('/')
def home():
    conn = get_db()
    properties = conn.execute("SELECT * FROM properties LIMIT 6").fetchall()
    stats = {
        'properties': conn.execute("SELECT COUNT(*) FROM properties").fetchone()[0],
        'happy_clients': 1247,
        'cities': 25,
        'agents': 48
    }
    conn.close()
    return render_template('index.html', properties=properties, stats=stats)

@app.route('/properties')
def properties_list():
    conn = get_db()
    location = request.args.get('location', '')
    max_price = request.args.get('max_price', '')
    min_price = request.args.get('min_price', '')
    bedrooms = request.args.get('bedrooms', '')
    prop_type = request.args.get('type', '')
    
    query = "SELECT * FROM properties WHERE 1=1"
    params = []
    
    if location:
        query += " AND location LIKE ?"
        params.append(f'%{location}%')
    if min_price:
        query += " AND price >= ?"
        params.append(min_price)
    if max_price:
        query += " AND price <= ?"
        params.append(max_price)
    if bedrooms:
        query += " AND bedrooms >= ?"
        params.append(bedrooms)
    if prop_type:
        query += " AND property_type = ?"
        params.append(prop_type)
    
    properties = conn.execute(query, params).fetchall()
    types = conn.execute("SELECT DISTINCT property_type FROM properties").fetchall()
    conn.close()
    return render_template('properties.html', properties=properties, types=types)

@app.route('/property/<int:id>')
def property_detail(id):
    conn = get_db()
    property = conn.execute("SELECT * FROM properties WHERE id = ?", (id,)).fetchone()
    if not property:
        flash('Property not found', 'error')
        return redirect(url_for('properties_list'))
    
    similar = conn.execute("SELECT * FROM properties WHERE property_type = ? AND id != ? LIMIT 3", 
                          (property['property_type'], id)).fetchall()
    conn.close()
    return render_template('detail.html', property=property, similar=similar)

@app.route('/contact', methods=['POST'])
def contact():
    conn = get_db()
    conn.execute("INSERT INTO contacts (name, email, phone, property_id, message) VALUES (?,?,?,?,?)",
                 (request.form['name'], request.form['email'], request.form.get('phone'), 
                  request.form.get('property_id'), request.form['message']))
    conn.commit()
    conn.close()
    flash('Thank you! A real estate agent will contact you soon.', 'success')
    return redirect(request.referrer or '/')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                           (username, password)).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash(f'Welcome back, {username}!', 'success')
            return redirect(url_for('admin'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('home'))

@app.route('/admin')
@login_required
def admin():
    conn = get_db()
    properties = conn.execute("SELECT * FROM properties ORDER BY id DESC").fetchall()
    messages = conn.execute("SELECT * FROM contacts ORDER BY created_at DESC LIMIT 20").fetchall()
    total = conn.execute("SELECT COUNT(*) FROM properties").fetchone()[0]
    avg_price = conn.execute("SELECT AVG(price) FROM properties").fetchone()[0] or 0
    
    conn.close()
    return render_template('admin.html', properties=properties, messages=messages, 
                          total=total, avg_price=int(avg_price), total_messages=len(messages))

@app.route('/add', methods=['POST'])
@login_required
def add_property():
    conn = get_db()
    conn.execute('''INSERT INTO properties 
                    (title, price, location, bedrooms, bathrooms, area_sqft, property_type, image_url, description, features) 
                    VALUES (?,?,?,?,?,?,?,?,?,?)''',
                 (request.form['title'], request.form['price'], request.form['location'],
                  request.form.get('bedrooms'), request.form.get('bathrooms'), request.form.get('area_sqft'),
                  request.form.get('property_type'), request.form.get('image_url'),
                  request.form.get('description'), request.form.get('features')))
    conn.commit()
    conn.close()
    flash('Property added successfully!', 'success')
    return redirect(url_for('admin'))

@app.route('/delete/<int:id>')
@login_required
def delete_property(id):
    conn = get_db()
    conn.execute("DELETE FROM properties WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    flash('Property deleted successfully', 'success')
    return redirect(url_for('admin'))

# EDIT PROPERTY ROUTE - Add this!
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_property(id):
    conn = get_db()
    
    if request.method == 'POST':
        # Update property
        conn.execute('''UPDATE properties 
                        SET title = ?, price = ?, location = ?, 
                            bedrooms = ?, bathrooms = ?, area_sqft = ?,
                            property_type = ?, image_url = ?, 
                            description = ?, features = ?
                        WHERE id = ?''',
                     (request.form['title'], request.form['price'], 
                      request.form['location'], request.form.get('bedrooms'),
                      request.form.get('bathrooms'), request.form.get('area_sqft'),
                      request.form.get('property_type'), request.form.get('image_url'),
                      request.form.get('description'), request.form.get('features'), id))
        conn.commit()
        conn.close()
        flash('Property updated successfully!', 'success')
        return redirect(url_for('admin'))
    
    # Get property for editing
    property = conn.execute("SELECT * FROM properties WHERE id = ?", (id,)).fetchone()
    conn.close()
    
    if not property:
        flash('Property not found', 'error')
        return redirect(url_for('admin'))
    
    return render_template('edit.html', property=property)

@app.route('/delete-message/<int:id>')
@login_required
def delete_message(id):
    conn = get_db()
    conn.execute("DELETE FROM contacts WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    flash('Message deleted', 'success')
    return redirect(url_for('admin'))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    host = os.environ.get('HOST', '127.0.0.1')
    print("\n" + "="*50)
    print("🏠 ESTATEPRO SYDNEY REAL ESTATE")
    print("="*50)
    print(f"\n✅ Server running at: http://{host}:{port}")
    print(f"🔑 Admin login: http://{host}:{port}/login")
    print("   Username: admin | Password: admin123")
    print("\n" + "="*50 + "\n")
    app.run(debug=True, host=host, port=port)
# Production configuration
if __name__ != '__main__':
    # Running on production server
    import logging
    logging.basicConfig(level=logging.INFO)
    
    # Use environment variables
    import os
    app.secret_key = os.environ.get('SECRET_KEY', app.secret_key)
