import sqlite3
import os
from contextlib import contextmanager

class Database:
    def __init__(self, db_path='instance/realestate.db'):
        self.db_path = db_path
        self.init_db()
    
    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()
    
    def init_db(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        with self.get_connection() as conn:
            c = conn.cursor()
            
            # Users table
            c.execute('''CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                email TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )''')
            
            # Properties table
            c.execute('''CREATE TABLE IF NOT EXISTS properties (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                price INTEGER NOT NULL,
                location TEXT NOT NULL,
                bedrooms INTEGER,
                bathrooms INTEGER,
                area_sqft INTEGER,
                property_type TEXT,
                image_url TEXT,
                description TEXT,
                features TEXT,
                status TEXT DEFAULT 'available',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )''')
            
            # Contacts table
            c.execute('''CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                property_id INTEGER,
                message TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (property_id) REFERENCES properties (id)
            )''')
            
            # Insert default admin
            admin = c.execute("SELECT * FROM users WHERE username = 'admin'").fetchone()
            if not admin:
                c.execute("INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
                         ('admin', 'admin123', 'admin@realestate.com'))
                print("✓ Admin user created")
            
            # Insert sample properties
            count = c.execute("SELECT COUNT(*) FROM properties").fetchone()[0]
            if count == 0:
                samples = [
                    ("Modern Downtown Loft", 450000, "New York, NY", 2, 2, 1200, "Apartment", 
                     "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800", 
                     "Beautiful modern loft in the heart of downtown with exposed brick walls, hardwood floors, and stunning city views.",
                     "Gym, Pool, Rooftop Deck, Parking"),
                    ("Suburban Family Home", 550000, "Los Angeles, CA", 4, 3, 2500, "House",
                     "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=800",
                     "Spacious family home in a quiet neighborhood. Features a large backyard, modern kitchen, and finished basement.",
                     "Garage, Garden, Fireplace, Central AC"),
                    ("Luxury Beachfront Villa", 1250000, "Miami, FL", 5, 4, 3800, "Villa",
                     "https://images.unsplash.com/photo-1613977257363-707ba9348b1c?w=800",
                     "Stunning beachfront property with direct ocean access. Features floor-to-ceiling windows, private pool, and panoramic views.",
                     "Pool, Beach Access, Smart Home, Security System"),
                    ("Cozy Mountain Cabin", 325000, "Denver, CO", 3, 2, 1800, "Cabin",
                     "https://images.unsplash.com/photo-1518780664697-55e3ad937233?w=800",
                     "Charming cabin nestled in the mountains. Perfect for weekend getaways or year-round living. Features a stone fireplace and wraparound deck.",
                     "Fireplace, Deck, Mountain Views, Hiking Trails"),
                    ("Urban Studio Apartment", 280000, "Chicago, IL", 1, 1, 650, "Apartment",
                     "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=800",
                     "Sleek studio in a brand new building. Walking distance to public transit, restaurants, and shopping.",
                     "Fitness Center, Rooftop, Bike Storage"),
                    ("Modern Townhouse", 475000, "Austin, TX", 3, 2, 1950, "Townhouse",
                     "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",
                     "Contemporary townhouse in a vibrant neighborhood. Open floor plan with high ceilings and smart home features.",
                     "Garage, Patio, Smart Home, Energy Efficient"),
                ]
                for s in samples:
                    c.execute('''INSERT INTO properties 
                                (title, price, location, bedrooms, bathrooms, area_sqft, property_type, image_url, description, features) 
                                VALUES (?,?,?,?,?,?,?,?,?,?)''', s)
                print(f"✓ Added {len(samples)} sample properties")
            
            conn.commit()
            print("✓ Database initialized successfully!")
    
    def get_properties(self, filters=None):
        with self.get_connection() as conn:
            query = "SELECT * FROM properties WHERE status = 'available'"
            params = []
            
            if filters:
                if filters.get('location'):
                    query += " AND location LIKE ?"
                    params.append(f"%{filters['location']}%")
                if filters.get('min_price'):
                    query += " AND price >= ?"
                    params.append(int(filters['min_price']))
                if filters.get('max_price'):
                    query += " AND price <= ?"
                    params.append(int(filters['max_price']))
                if filters.get('bedrooms'):
                    query += " AND bedrooms >= ?"
                    params.append(int(filters['bedrooms']))
                if filters.get('property_type'):
                    query += " AND property_type = ?"
                    params.append(filters['property_type'])
            
            query += " ORDER BY price ASC"
            return conn.execute(query, params).fetchall()
    
    def get_property(self, id):
        with self.get_connection() as conn:
            return conn.execute("SELECT * FROM properties WHERE id = ?", (id,)).fetchone()
    
    def add_property(self, data):
        with self.get_connection() as conn:
            conn.execute('''INSERT INTO properties 
                        (title, price, location, bedrooms, bathrooms, area_sqft, property_type, image_url, description, features) 
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                        (data['title'], data['price'], data['location'], 
                         data.get('bedrooms'), data.get('bathrooms'), data.get('area_sqft'),
                         data.get('property_type'), data.get('image_url'), 
                         data.get('description'), data.get('features')))
            conn.commit()
            return True
    
    def delete_property(self, id):
        with self.get_connection() as conn:
            conn.execute("DELETE FROM properties WHERE id = ?", (id,))
            conn.commit()
            return True
    
    def add_contact(self, data):
        with self.get_connection() as conn:
            conn.execute('''INSERT INTO contacts (name, email, phone, property_id, message) 
                        VALUES (?, ?, ?, ?, ?)''',
                        (data['name'], data['email'], data.get('phone'), 
                         data.get('property_id'), data['message']))
            conn.commit()
            return True
    
    def get_contacts(self, limit=50):
        with self.get_connection() as conn:
            return conn.execute('''SELECT * FROM contacts ORDER BY created_at DESC LIMIT ?''', (limit,)).fetchall()
    
    def get_stats(self):
        with self.get_connection() as conn:
            total = conn.execute("SELECT COUNT(*) FROM properties").fetchone()[0]
            avg_price = conn.execute("SELECT AVG(price) FROM properties").fetchone()[0] or 0
            return {'total': total, 'avg_price': int(avg_price)}
    
    def verify_user(self, username, password):
        with self.get_connection() as conn:
            user = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                               (username, password)).fetchone()
            return user

db = Database()
