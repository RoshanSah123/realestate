import sqlite3

# Connect to the database
conn = sqlite3.connect('instance/realestate.db')
c = conn.cursor()

# Clear existing properties
c.execute("DELETE FROM properties")

# Sydney properties data
sydney_properties = [
    # Sydney CBD and Eastern Suburbs
    ("Sydney Harbour Penthouse", 3500000, "Sydney CBD, NSW", 4, 3, 250, "Apartment", 
     "https://images.unsplash.com/photo-1523217582562-09d0e9932b6e?w=800", 
     "Luxurious penthouse with stunning Sydney Harbour Bridge and Opera House views. Features floor-to-ceiling windows, private rooftop terrace, and premium finishes.",
     "Harbour Views, Rooftop Terrace, Secure Parking, Concierge"),
    
    ("Bondi Beachfront Apartment", 1850000, "Bondi Beach, NSW", 2, 2, 95, "Apartment",
     "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800",
     "Modern apartment just steps from iconic Bondi Beach. Enjoy ocean breezes and coastal lifestyle with cafes and restaurants at your doorstep.",
     "Ocean Views, Beach Access, Gym, Secure Building"),
    
    ("Mosman Family Home", 2800000, "Mosman, NSW", 5, 3, 320, "House",
     "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=800",
     "Spacious family home in prestigious Mosman. Features large backyard, swimming pool, and modern renovations throughout.",
     "Pool, Garden, Double Garage, Study Room"),
    
    ("Manly Beach House", 2200000, "Manly, NSW", 4, 2, 200, "House",
     "https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=800",
     "Beautiful beach house minutes from Manly Wharf and famous Shelly Beach. Perfect for beach lovers and families.",
     "Beach Access, Courtyard, Modern Kitchen, Air Conditioning"),
    
    # Western Sydney
    ("Parramatta Riverside Apartment", 750000, "Parramatta, NSW", 2, 2, 85, "Apartment",
     "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800",
     "Contemporary apartment overlooking Parramatta River. Close to shops, restaurants, and public transport.",
     "River Views, Pool, Gym, Secure Parking"),
    
    ("Blacktown Family Home", 950000, "Blacktown, NSW", 4, 2, 180, "House",
     "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",
     "Spacious family home on large block. Great for first-home buyers and investors with potential for granny flat.",
     "Large Backyard, Garage, Close to Schools, Train Station"),
    
    # Northern Beaches
    ("Dee Why Ocean View", 1650000, "Dee Why, NSW", 3, 2, 120, "Apartment",
     "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=800",
     "Stunning ocean view apartment in Dee Why. Walking distance to beach, cafes, and shops.",
     "Ocean Views, Balcony, Modern Finishes, Lift Access"),
    
    ("Collaroy Beach House", 1950000, "Collaroy, NSW", 4, 3, 220, "House",
     "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=800",
     "Beautiful beach house with direct access to Collaroy Beach. Perfect for coastal living.",
     "Beach Access, Multiple Balconies, Modern Kitchen, Parking"),
    
    # Inner West
    ("Newtown Heritage Terrace", 1450000, "Newtown, NSW", 3, 1, 150, "Townhouse",
     "https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=800",
     "Charming Victorian terrace in vibrant Newtown. Original features with modern comforts.",
     "Period Features, Courtyard, High Ceilings, Close to Shops"),
    
    ("Balmain Waterfront", 3200000, "Balmain, NSW", 4, 3, 280, "House",
     "https://images.unsplash.com/photo-1613490493576-7fde63acd811?w=800",
     "Rare waterfront property in sought-after Balmain. Panoramic city and harbour views.",
     "Waterfront, Jetty, City Views, Double Garage"),
    
    # North Shore
    ("Chatswood Modern Townhouse", 1350000, "Chatswood, NSW", 3, 2, 160, "Townhouse",
     "https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?w=800",
     "Contemporary townhouse in Chatswood's best location. Walk to station, shops, and schools.",
     "Secure Parking, Modern Kitchen, Low Maintenance, Close to Transport"),
    
    ("Hornsby Family Home", 1150000, "Hornsby, NSW", 5, 3, 300, "House",
     "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=800",
     "Large family home on expansive grounds. Perfect for growing families needing space.",
     "Large Garden, Swimming Pool, Multiple Living Areas, Workshop"),
    
    # South Sydney
    ("Hurstville Modern Duplex", 1280000, "Hurstville, NSW", 4, 3, 190, "Townhouse",
     "https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=800",
     "Brand new duplex in Hurstville's premier location. High-end finishes throughout.",
     "New Build, High Ceilings, Modern Kitchen, Double Garage"),
    
    ("Cronulla Beach Apartment", 1100000, "Cronulla, NSW", 2, 2, 90, "Apartment",
     "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800",
     "Beachfront apartment with stunning ocean views. Enjoy the famous Cronulla beach lifestyle.",
     "Ocean Views, Beach Access, Pool, Gym"),
    
    # North West
    ("Castle Hill Executive Home", 1650000, "Castle Hill, NSW", 5, 3, 350, "House",
     "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800",
     "Executive home in Castle Hill's best street. Premium finishes and spacious layout.",
     "Large Block, Modern Design, Pool, Triple Garage"),
    
    ("Ryde Waterfront Apartment", 950000, "Ryde, NSW", 2, 2, 100, "Apartment",
     "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800",
     "Waterfront apartment with stunning Parramatta River views. Peaceful location close to city.",
     "River Views, Secure Parking, Modern Kitchen, Balcony"),
    
    # Hills District
    ("Baulkham Hills Family Home", 1250000, "Baulkham Hills, NSW", 4, 2, 240, "House",
     "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",
     "Spacious family home in quiet street. Close to top schools and shopping centers.",
     "Large Backyard, Modern Kitchen, Air Conditioning, Garage"),
    
    ("Kellyville Modern House", 1480000, "Kellyville, NSW", 5, 3, 280, "House",
     "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=800",
     "Modern family home in sought-after Kellyville. Open plan living with premium finishes.",
     "Double Garage, Pool, Landscaped Gardens, Study Room"),
]

# Insert Sydney properties
for prop in sydney_properties:
    c.execute('''INSERT INTO properties 
                (title, price, location, bedrooms, bathrooms, area_sqft, property_type, image_url, description, features) 
                VALUES (?,?,?,?,?,?,?,?,?,?)''', prop)

# Commit changes
conn.commit()

# Get count
count = c.execute("SELECT COUNT(*) FROM properties").fetchone()[0]
print(f"\n✅ Database updated successfully!")
print(f"📊 Added {count} Sydney properties to the database")
print("\n📍 Sydney suburbs included:")
print("   - CBD, Bondi Beach, Mosman, Manly, Parramatta")
print("   - Blacktown, Dee Why, Collaroy, Newtown, Balmain")
print("   - Chatswood, Hornsby, Hurstville, Cronulla")
print("   - Castle Hill, Ryde, Baulkham Hills, Kellyville")
print("\n💰 Price range: $750,000 - $3,500,000")
print("🏠 Property types: Houses, Apartments, Townhouses")

# Close connection
conn.close()
