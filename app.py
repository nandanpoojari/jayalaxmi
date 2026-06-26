# Importing the essentials:
# Flask for web framework, render_template for HTML pages,
# request/session/redirect/url_for for handling forms and navigation,flash for user-friendly messages.
# models.py holds our database setup and User/Feedback models.
from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, User, Feedback
from flask import session, render_template

# werkzeug.security helps us hash and check passwords securely.
from werkzeug.security import generate_password_hash, check_password_hash
import os

# Initialize the Flask app. The instance_relative_config=True lets us keep
# config and database files in a separate "instance" folder.
app = Flask(__name__, instance_relative_config=True)

# Security key for sessions and cookies. (This should be changed to a strong random value!)
app.config['SECRET_KEY'] = 'change_this_to_a_secure_random_key'

# Database setup: SQLite file stored inside the instance folder.
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(app.instance_path, 'shop.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Make sure the instance folder exists so the database file can live there.
os.makedirs(app.instance_path, exist_ok=True)

# Hook up SQLAlchemy with our app.
db.init_app(app)

# Create all database tables (User, Feedback, etc.) when the app starts.
with app.app_context():
    db.create_all()


# Product catalog (hardcoded demo)

# This dictionary acts like a mini database of products.
# Categories: Menswear (with brands), Womenswear, Children Wear.
PRODUCTS = {
   "Menswear": {
        "Peter England": [
            {"id": 1, "name": "Formal Shirt-Maroon", "price": 1200, "img": "maroon.jpg"},
            {"id": 2, "name": "Formal Shirt-black", "price": 1500, "img": "black.jpg"},
            {"id": 3, "name": "Formal Shirt-checkered green", "price": 1200, "img": "green.jpg"},
             {"id":4, "name": "Formal Shirt-golden yellow", "price": 1300, "img": "yellow.jpg"},
            {"id": 5, "name": "Grey slim Fit Trouser", "price": 1000, "img": "grey.jpg"},
            {"id": 6, "name": "Textured Flat Front Formal Trousers,Navy", "price": 1200, "img": "navy.jpg"},
            {"id": 7, "name": "Solid Flat front Super Slim Fit trouser", "price": 1600, "img": "slim.jpg"},
             {"id": 8, "name": "T-Shirt:red", "price": 600, "img": "red.jpg"},
            {"id": 9, "name": "Check Flat front Formal Trouser - Cream", "price": 1500, "img": "cream.jpg"}
        ],
        "Flying Machine": [
            {"id": 10, "name": "Plaid Checked Herringbone Shirt", "price": 1700, "img": "plaid.jpg"},
            {"id": 11, "name": "Vertical Striped Dobby Shirt", "price": 1400, "img": "dobby.jpg"},
            {"id": 12, "name": "Slim Fit Printed Shirt", "price": 1600, "img": "printed.jpg"},
            {"id": 13, "name": "Tartan Checked Slim Fit shirt", "price": 1500, "img": "tartan.jpg"},
            {"id": 14, "name": "Solid Relaxed Fit sweatshirt", "price": 1300, "img": "sweat.jpg"},
            {"id": 15, "name": "Flying Machine Red Jacket ", "price": 2800, "img": "bomber.jpg"},
            {"id": 16, "name": "Regular Fit cargo trousers", "price": 1800, "img": "cargo.jpg"},
            {"id": 17, "name": "slim fit cargo Trousers", "price": 1700, "img": "slimcargo.jpg"},
            {"id": 18, "name": "Mid Rise Joggers", "price": 1300, "img": "joggers.jpg"}

        ],
        "Ramraj": [
            {"id": 19, "name": "Mens Matching Border Dhoti & Shirt Combo Maroon", "price": 1000, "img": "ramraj1.jpg"},
            {"id": 20, "name": "Men Tissue Gold Dhoti & Full Sleeves Shirt Set", "price": 1600, "img": "ramraj2.jpg"},
            {"id": 21, "name": "Mens Matching Border Dhoti & Shirt Combo Orange", "price": 900, "img": "ramraj3.jpg"},
            {"id": 22, "name": "Mens Matching Border Dhoti & Shirt Combo Green", "price": 1000, "img": "ramraj4.jpg"},
            {"id": 23, "name": "Mens Vetti Vaaram Matching Border Dhoti & Shirt Combo blue", "price": 800, "img": "ramraj5.jpg"},
            {"id": 24, "name": "Ramraj Men's Cotton Wedding Set", "price": 2800, "img": "ramraj6.jpg"},
            {"id": 25, "name": "Ramraj Men's Pure Silk Wedding Set", "price": 18000, "img": "ramraj7.jpg"},
            {"id": 26, "name": "RAMRAJ COTTON Men's Macho Colour Shirt & Matching Border Tissue Dhoti Set", "price": 1700, "img":"ramraj8.jpg"},
            {"id": 27, "name": "RAMraj Cotton Men's Luxor Gold Half Sleeves Shirt", "price": 1600, "img": "ramraj9.jpg"}
        ],
       
  "Allen Solly": [
    {"id": 28, "name": "Allen Solly Men's Solid Slim Fit Casual Shirt", "price": 2100, "img": "allensolly1.jpg"},
    {"id": 29, "name": "Allen Solly Men's Solid Full Sleeve Casual Shirt", "price": 2000, "img": "allensolly2.jpg"},
    {"id": 30, "name": "Allen Solly Men's Slim Fit Check Full Sleeves Formal Shirt", "price": 2500, "img": "allensolly3.jpg"},
    {"id": 31, "name": "Allen Solly Men's Solid Crew Neck T-shirt", "price": 1300, "img": "allensolly4.jpg"},
    {"id": 32, "name": "Allen Solly Men's Graphic Print Crew Neck T-shirt", "price": 800, "img": "allensolly5.jpg"},
    {"id": 33, "name": "Allen Solly Men's Printed Polo Neck T-Shirt", "price": 1500, "img": "allensolly6.jpg"},
    {"id": 34, "name": "Allen Solly Men's Relaxed Cargo Trousers", "price": 1900, "img": "allensolly7.jpg"},
    {"id": 35, "name": "Allen Solly Men's Comfort Fit Solid Casual Trousers", "price": 1700, "img": "allensolly8.jpg"},
    {"id": 36, "name": "Allen Solly Men's Full Sleeve Solid Jacket", "price": 2600, "img": "allensolly9.jpg"}
  ],
  "Arrow": [
    {"id": 37, "name": "Arrow Men's Tailored Fit Dobby Shirt", "price": 3000, "img": "arrow1.jpg"},
    {"id": 38, "name": "Arrow Men Liberty Classic Fit Solid Shirt", "price": 2000, "img": "arrow2.jpg"},
    {"id": 39, "name": "Arrow Sport Men's Manhattan Slim Fit Twill Shirt", "price": 1200, "img": "arrow3.jpg"},
    {"id": 40, "name": "Arrow Men Liberty Regular Fit Textured Shirt At NykaaMan", "price": 1300, "img": "arrow4.jpg"},
    {"id": 41, "name": "Arrow Sport Men's Slim Fit Checked Shirt", "price": 1600, "img": "arrow5.jpg"},
    {"id": 42, "name": "Arrow Men Solid Slim Fit Formal Shirt", "price": 1000, "img": "arrow6.jpg"},
    {"id": 43, "name": "Mens Arrow Sport Tartan Checked Outdoor Shacket", "price": 1700, "img": "arrow7.jpg"},
    {"id": 44, "name": "Arrow Men's Slim Fit Smart Formal Shirt", "price": 1500, "img": "arrow8.jpg"},
    {"id": 45, "name": "Arrow Men's Geometric Printed Manhattan Slim Fit Shirt", "price": 1200, "img": "arrow9.jpg"}
  ],
  "Indian Terrain": [
    {"id": 46, "name": "Indian Terrain Men's Graphic Print Crew Neck T-Shirt", "price": 1000, "img": "indianterrain1.jpg"},
    {"id": 47, "name": "Men's Checked Full Sleeve Cotton Shirt", "price": 1100, "img": "indianterrain2.jpg"},
    {"id": 48, "name": "Indian Terrain Men Solid Casual", "price": 1400, "img": "indianterrain3.jpg"},
    {"id": 49, "name": "Indian Terrain Men's Chiseled Machine Washable Shirt", "price": 1800, "img": "indianterrain4.jpg"},
    {"id": 50, "name": "Indian Terrain Men's Solid Full Sleeve Cotton Stretch Shirt", "price": 2000, "img": "indianterrain5.jpg"},
    {"id": 51, "name": "Indian Terrain Men's Checked Half Sleeve Shirt", "price": 900, "img": "indianterrain6.jpg"},
    {"id": 52, "name": "Indian Terrain Men's Classic Fit Solid Half Sleeve Shirt", "price": 1600, "img": "indianterrain7.jpg"},
    {"id": 53, "name": "Indian Terrain Men Checkered Casual White Shirt", "price": 1200, "img": "indianterrain8.jpg"},
    {"id": 54, "name": "Indian Terrain Classic Fit Checked Casual Shirt", "price": 1100, "img": "indianterrain9.jpg"}
  ],
  "Monte Bianco": [
    {"id": 55, "name": "Monte BIANCO Men's Slim Fit Shirt", "price": 1300, "img": "montebianco1.jpg"},
    {"id": 56, "name": "Monte BIANCO Men's Embroidered Regular Fit Sweatshirt", "price": 2200, "img": "montebianco2.jpg"},
    {"id": 57, "name": "Monte BIANCO Men's Patch Pocket Shirt", "price": 1300, "img": "montebianco3.jpg"},
    {"id": 58, "name": "Monte BIANCO Men's Regular Fit Crew-Neck Full Sleeve T-Shirt", "price": 1299, "img": "montebianco4.jpg"},
    {"id": 59, "name": "Monte BIANCO Men's Regular Fit Henley T-Shirt", "price": 1499, "img": "montebianco5.jpg"},
    {"id": 60, "name": "Monte BIANCO Men's Slim Fit Henley T-Shirt", "price": 1500, "img": "montebianco6.jpg"},
    {"id": 61, "name": "MONTE BIANCO Men Slim Fit Flat-Front Chinos ", "price": 1999, "img": "montebianco7.jpg"},
    {"id": 62, "name": "MONTE BIANCO Men Flat-Front Regular Fit Trousers For Men", "price": 1999, "img": "montebianco8.jpg"},
    {"id": 63, "name": "Monte BIANCO Men's Regular Fit Jacket", "price": 2600, "img": "montebianco9.jpg"}
  ],
  "Van Huesen": [
    {"id": 64, "name": "Van Heusen Men's Striped Round Neck Sweater", "price": 1390, "img": "vanhuesen1.jpg"},
    {"id": 65, "name": "Van Heusen Men Textured Casual Jacket At NykaaMan", "price": 1300, "img": "vanhuesen2.jpg"},
    {"id": 66, "name": "Van Heusen Men's Printed Puffer Jacket", "price": 2500, "img": "vanhuesen3.jpg"},
    {"id": 67, "name": "Van Heusen Men's Printed Formal Shirt", "price": 1800, "img": "vanhuesen4.jpg"},
    {"id": 68, "name": "Van Heusen Men's Printed Half Sleeves Party Shirt", "price": 1500, "img": "vanhuesen5.jpg"},
    {"id": 69, "name": "Van Heusen Solid Formal Shirt for Men", "price": 1000, "img": "vanhuesen6.jpg"},
    {"id": 70, "name": "Van Heusen Men's Solid Polo T-Shirt", "price": 1000, "img": "vanhuesen7.jpg"},
    {"id": 71, "name": "Men Van Heusen Cotton Regular Fit Polo T-Shirt", "price": 900, "img": "vanhuesen8.jpg"},
    {"id": 72, "name": "Van Heusen Solid Men Polo Neck", "price": 950, "img": "vanhuesen9.jpg"}
  ],
  "Technosports": [
    {"id": 73, "name": "Technosport Men Full Sleeve Solid Jacket", "price": 700, "img": "technosports1.jpg"},
    {"id": 74, "name": "Technosport Men's Slim Fit Jacket", "price": 1300, "img": "technosports2.jpg"},
    {"id": 75, "name": "Technosport Men's Slim Fit High Neck Sports Jacket", "price": 800, "img": "technosports3.jpg"},
    {"id": 76, "name": "Technosport Poly Solid Men Slim Fit Round Neck Sports T-Shirt", "price": 600, "img": "technosports4.jpg"},
    {"id": 77, "name": "Men Technosport Solid Slim Fit Round Neck Sports T-shirt NykaaMan", "price": 600, "img": "technosports5.jpg"},
    {"id": 78, "name": "Men's Slim Fit Polo T-shirt", "price": 800, "img": "technosports6.jpg"},
    {"id": 79, "name": "Technosport Men's Slim Fit Sports Trackpants", "price": 900, "img": "technosports7.jpg"},
    {"id": 80, "name": "Technosport Men's Slim Fit Sports Track Pants", "price": 800, "img": "technosports8.jpg"},
    {"id": 81, "name": "Technosport Men Solid Fit Sports Cargo Nykaa Fashion", "price": 1000, "img": "technosports9.jpg"}
  ],
  "Pepe Jeans": [
    {"id": 82, "name": "Pepe Jeans Men's Tapered Jeans", "price": 1500, "img": "pepejeans1.jpg"},
    {"id": 83, "name": "Pepe Jeans Men's Mid Rise Over Dyed Stretch Cargos", "price": 1999, "img": "pepejeans2.jpg"},
    {"id": 84, "name": "Pepe Jeans Men's Regular Fit Mid Rise Jeans", "price": 2000, "img": "pepejeans3.jpg"},
    {"id": 85, "name": "Pepe Jeans Men's Tapered Fit Light Fade Jeans", "price": 1500, "img": "pepejeans4.jpg"},
    {"id": 86, "name": "Pepe Jeans Holborne Mid Rise Straight Jeans", "price": 1500, "img": "pepejeans5.jpg"},
    {"id": 87, "name": "Pepe Jeans Men's Mid Rise Straight Fit Stretchable Jeans", "price": 1600, "img": "pepejeans6.jpg"},
    {"id": 88, "name": "Pepe Jeans Men's Straight Fit Mid Rise Jeans", "price": 1400, "img": "pepejeans7.jpg"},
    {"id": 89, "name": "Pepe Jeans Men Lightly Washed Bootcut Jeans For Men", "price": 1460, "img": "pepejeans8.jpg"},
    {"id": 90, "name": "Pepe Jeans Jeans 'Hatch' male blue plain colored", "price": 2350, "img": "pepejeans9.jpg"}
 ],
     "Levis": [
    {"id": 91, "name": "Men Levi's Black Graphic Regular Slim Fit T-Shirt ", "price": 850, "img": "levis1.jpg"},
    {"id": 92, "name": "Levi's Men's Ultra-Soft Cotton 300 Ls Classic Round Neck T-Shirt", "price": 700, "img": "levis3.jpg"},
    {"id": 93, "name": "Levi'S Solid Men Polo Neck Blue T-shirt", "price": 800, "img": "levis2.jpg"},
    {"id": 94, "name": "Levi's Men's Brand Logo Crew Neck T-Shirt", "price": 1200, "img": "levis4.jpg"},
    {"id": 95, "name": "Levi's Men Round Neck Maroon T-shirt", "price": 1000, "img": "levis5.jpg"},
    {"id": 96, "name": "Levi's Men Crew Neck T-Shirts", "price": 1500, "img": "levis6.jpg"},
    {"id": 97, "name": "Levi's Men Slim Fit T-Shirt", "price": 1400, "img": "levis7.jpg"},
    {"id": 98, "name": "Levi's Men's Solid Polo Neck T-Shirt", "price": 900, "img": "levis8.jpg"},
    {"id": 99, "name": "Levi's Men's Striped Slim Fit T-Shirt", "price": 1100, "img": "levis9.jpg"}
  ],
  "Louis Phillippe": [
    {"id": 100, "name": "Louis Philippe Men's Striped Full Sleeves Shirt", "price": 1600, "img": "louisphillippe1.jpg"},
    {"id": 101, "name": "Louis Philippe Men's Striped Full Sleeves Casual Shirt", "price": 1800, "img": "louisphillippe2.jpg"},
    {"id": 102, "name": "Louis Philippe Men's Sport Textured Full Sleeves Shirt", "price": 3400, "img": "louisphillippe3.jpg"},
    {"id": 103, "name": "Louis Philippe Men's Graphic Printed Full Sleeve Sweatshirt", "price": 1600, "img": "louisphillippe4.jpg"},
    {"id": 104, "name": "Louis Philippe Men's Solid Half Sleeves Casual Polo Neck Collar T-shirt", "price": 800, "img": "louisphillippe5.jpg"},
    {"id": 105, "name": "Louis Philippe Men's Solid Formal Shirt", "price": 2400, "img": "louisphillippe6.jpg"},
    {"id": 106, "name": "Louis Philippe Men's Colorblock Polo Neck T-Shirt", "price": 1070, "img": "louisphillippe7.jpg"},
    {"id": 107, "name": "Louis Philippe Sport Men's Super Slim Fit Printed Casual Shirt", "price": 1660, "img": "louisphillippe8.jpg"},
    {"id": 108, "name": "Louis Philippe Beige Textured Casual Full Sleeves Men Regular Fit Jacket", "price": 2600, "img": "louisphillippe9.jpg"}
  ]
     },

    "Womenswear": { 
  "Sarees": [
    {"id": 109, "name": "Soft Banarasi silk Kalamkari saree", "price": 6000, "img": "sarees1.jpeg"},
    {"id": 110, "name": "Fancy sugar stone work saree", "price": 5500, "img": "sarees2.jpeg"},
    {"id": 111, "name": "Kashmiri Pashmina position weave saree", "price": 5999, "img": "sarees3.jpeg"},
    {"id": 112, "name": "Luxury Kashmiri Pashmina position weaving saree", "price": 7500, "img": "sarees4.jpeg"},
    {"id": 113, "name": "Fancy sugar stone work saree", "price": 6000, "img": "sarees5.jpeg"},
    {"id": 114, "name": "classic Banarasi Silk saree- peacock blue", "price": 9800, "img": "sarees6.jpeg"},
    {"id": 115, "name": "Cream Banarasi brocade with golden weaving saree", "price": 10200, "img": "sarees7.jpeg"},
    {"id": 116, "name": "Traditional Banarasi silk saree", "price": 9500, "img": "sarees8.jpeg"},
    {"id": 117, "name": "Traditional Banarasi silk saree", "price": 8000, "img": "sarees9.jpeg"}
  ],
  "Salwars": [
    {"id": 118, "name": "Cotton-Green Embroidered  Semi Stitched Salwar", "price": 2200, "img": "salwars1.jpg"},
    {"id": 119, "name": "Blue Net Womens Salwar Suit", "price": 2900, "img": "salwars2.jpg"},
    {"id": 120, "name": "Red Embroidered Salwar Suit", "price": 3500, "img": "salwars3.jpg"},
    {"id": 121, "name": "Green Net Semi Stitched Salwar", "price": 2700, "img": "salwars4.jpg"},
    {"id": 122, "name": "Pink Fancy Work Women's Salwar", "price": 2200, "img": "salwars5.jpg"},
    {"id": 123, "name": "Orange Fancy Work Women's Salwar", "price": 3000, "img": "salwars6.jpg"},
    {"id": 124, "name": "Teal Net Sequins Embroidered Slit Pant Style Salwar Suit", "price": 3300, "img": "salwars7.jpg"},
    {"id": 125, "name": "Black  Embroidered Work Salwar Suit", "price": 3400, "img": "salwars8.jpg"},
    {"id": 126, "name": "Silk Mustard Festive  Salwar Suit ", "price": 3600, "img": "salwars9.jpg"}
  ],
  "ShirtingAndSuiting": [
    {"id": 127, "name": "Formal  Fabric White poplin cotton Dress Shirt&suit", "price": 9000, "img": "shirting&suiting1.jpg"},
    {"id": 128, "name": "Women's Solid Formal Shirt", "price": 1600, "img": "shirting&suiting2.jpg"},
    {"id": 129, "name": "Women's Solid Grey Blazer Suit Set", "price": 3500, "img": "shirting&suiting3.jpg"},
    {"id": 130, "name": "Women's Shawl Lapel Business Suits", "price": 6000, "img": "shirting&suiting4.jpg"},
    {"id": 131, "name": "Women's Blazer And Trousers Suit Set", "price": 7000, "img": "shirting&suiting5.jpg"},
    {"id": 132, "name": "Women's Relaxed Opaque Striped Formal Shirt", "price": 2200, "img": "shirting&suiting6.jpg"},
    {"id": 133, "name": "Women's Solid Formal Shirt-maroon", "price": 2500, "img": "shirting&suiting7.jpg"},
    {"id": 134, "name": "Women's Slim Fit Printed Formal Shirt", "price": 1200, "img": "shirting&suiting8.jpg"},
    {"id": 135, "name": "Women's Classic Floral Semi Sheer Printed Formal Shirt", "price": 1300, "img": "shirting&suiting9.jpg"}
  ],
  "Kurthies": [
    {"id": 136, "name": "deep maroon kurti", "price": 3000, "img": "kurthies1.jpg"},
    {"id": 137, "name": "Luxurious Wine Floral Ready to Wear Silk Kurti Set", "price": 2999, "img": "kurthies2.jpg"},
    {"id": 138, "name": "Luxury Red Kurti", "price": 2200, "img": "kurthies3.jpg"},
    {"id": 139, "name": "Cream kurti", "price": 2500, "img": "kurthies4.jpg"},
    {"id": 140, "name": "Luxury Design Kurti ", "price": 900, "img": "kurthies5.jpg"},
    {"id": 141, "name": "Wine Premium Designer Kurti", "price": 3900, "img": "kurthies6.jpg"},
    {"id": 142, "name": "Stunning Pink Designer Sharara Kurti", "price": 2200, "img": "kurthies7.jpg"},
    {"id": 143, "name": "Luxurious Rose Red Ready to Wear Silk Kurti ", "price": 2800, "img": "kurthies8.jpg"},
    {"id": 144, "name": "Luxurious Lavender Ready to Wear Silk Kurti", "price": 3000, "img": "kurthies9.jpg"}
  ],
  "Bottoms": [
    {"id": 145, "name": " Women Cotton Comfort High-Rise Jeans", "price": 1500, "img": "bottoms1.jpg"},
    {"id": 146, "name": "Women's High Waist Straight Fit Casual Jeans", "price": 1400, "img": "bottoms2.jpg"},
    {"id": 147, "name": "Women's Maytime Straight Jeans", "price": 1500, "img": "bottoms3.jpg"},
    {"id": 148, "name": "Women's Wide Leg Palazzo Pants", "price": 1700, "img": "bottoms4.jpg"},
    {"id": 149, "name": "Women's Slim Fit Solid Cargos Trousers", "price": 2000, "img": "bottoms5.jpg"},
    {"id": 150, "name": "Women High-Rise Wrinkle Free Trousers", "price": 900, "img": "bottoms6.jpg"},
    {"id": 151, "name": "Women's Textured Flat Front Formal Trousers", "price": 1400, "img": "bottoms7.jpg"},
    {"id": 152, "name": "Women's Worklyf Regular Straight Pants", "price": 1500, "img": "bottoms8.jpg"},
    {"id": 153, "name": "Women's High-Rise Wrinkle Free Trousers", "price": 1700, "img": "bottoms9.jpg"}
  ],
  "Nighty": [
    {"id": 154, "name": "Women's Floral Embroidery Nighty", "price": 800, "img": "nighty1.jpg"},
    {"id": 155, "name": "Women's Tulip Satin Nighty", "price": 1500, "img": "nighty2.jpg"},
    {"id": 156, "name": "Women's Satin Maxi Nighty Gown", "price": 900, "img": "nighty3.jpg"},
    {"id": 157, "name": "Women's Printed Satin Maxi Nighty", "price": 600, "img": "nighty4.jpg"},
    {"id": 158, "name": "Mulberry Smoke Satin Nighty", "price": 1200, "img": "nighty5.jpg"},
    {"id": 159, "name": "Women's Printed Cotton Nightwear Nighty", "price": 900, "img": "nighty6.jpg"},
    {"id": 160, "name": "Elegant Embroidered Full Length Nighty with Pockets", "price": 800, "img": "nighty7.jpg"},
    {"id": 161, "name": "Floral Print Long Nighty", "price": 900, "img": "nighty8.jpg"},
    {"id": 162, "name": "Pretty Florals Long Nighty", "price": 700, "img": "nighty9.jpg"}
  ]
},
    "Kidswear":{
  "Sibling Sets":[
  {"id": 163, "name": "Heavy Embellished Sibling Set", "price": 3500, "img": "siblingsets1.jpg"},
  {"id": 164, "name": "Sibling Set Pure Chanderi Jacket", "price": 2800, "img": "siblingsets2.jpg"},
  {"id": 165, "name": "brothers traditional set", "price": 4000, "img": "siblingsets3.jpg"},
  {"id": 190, "name": "Festive cotton Sibling Combo", "price": 3600, "img": "siblingsets4.jpg"},
  {"id": 191, "name": "printed Sibling Set", "price": 2700, "img": "siblingsets5.jpg"},
  {"id": 192, "name": "Festive Silk Anarkali Suit Set", "price": 4000, "img": "siblingsets6.jpg"}
],
  "Ceremony Charmers": [
  {"id": 166, "name": "Boys Indo Western Dress", "price": 3200, "img": "ceremonycharmer1.jpg"},
  {"id": 167, "name": "Girl's Party Wear Dress", "price": 3500, "img": "ceremonycharmer2.jpg"},
  {"id": 168, "name": "girls Festival Outfit", "price": 2800, "img": "ceremonycharmer3.jpg"},
  {"id": 193, "name": "Boys Regal Sherwani Set", "price": 3700, "img": "ceremonycharmer4.jpg"},
  {"id": 194, "name": "Girls Embroidered Lehenga", "price": 3900, "img": "ceremonycharmer5.jpg"},
  {"id": 195, "name": "Boys Classic Blazer Outfit", "price": 3400, "img": "ceremonycharmer6.jpg"}
],
  "Heritage Minis": [
  {"id": 169, "name": "Boys Printed Straight Kurta & Pyjama", "price": 2000, "img": "heritageminis1.jpg"},
  {"id": 170, "name": "Girls kurtha set", "price": 1800, "img": "heritageminis2.jpg"},
  {"id": 171, "name": "Royal Wine Butti Boy’s Kurta Pyjama Set", "price": 2000, "img": "heritageminis3.jpg"},
  {"id": 196, "name": "Boys Cotton Heritage Kurta", "price": 1900, "img": "heritageminis4.jpg"},
  {"id": 197, "name": "Girls Traditional Anarkali Set", "price": 2100, "img": "heritageminis5.jpg"},
  {"id": 198, "name": "Boys Festive Angrakha Outfit", "price": 2200, "img": "heritageminis6.jpg"}
]
},
  'watches': {
  "Timex": [
  {"id": 172, "name": "Timex Marlin Round Analog Watch", "price": 14000, "img": "timex1.jpg"},
  {"id": 173, "name": "Timex Men Black Analog Dial Watch", "price": 5000, "img": "timex2.jpg"},
  {"id": 174, "name": "Timex Signio Round Analog Watch", "price": 10000, "img": "timex3.jpg"},
  {"id": 199, "name": "Timex Expedition Field Chronograph", "price": 11500, "img": "timex4.jpg"},
  {"id": 200, "name": "Timex Weekender Classic Strap Watch", "price": 4200, "img": "timex5.jpg"},
  {"id": 201, "name": "Timex Waterbury Traditional Watch", "price": 10500, "img": "timex6.jpg"}
],
  "Titan": [
  {"id": 175, "name": "Titan Women's Glam It Up Strap Analog Watch", "price": 5500, "img": "titan1.jpg"},
  {"id": 176, "name": "Titan Men's Karishma Blue Dial Analog Watch", "price": 2500, "img": "titan2.jpg"},
  {"id": 177, "name": "Titan Workwear Quartz Analog Watch", "price": 3900, "img": "titan3.jpg"},
  {"id": 202, "name": "Titan Edge Ceramic Watch", "price": 25000, "img": "titan4.jpg"},
  {"id": 203, "name": "Titan Raga Women's Rose Gold Watch", "price": 6800, "img": "titan5.jpg"},
  {"id": 204, "name": "Titan Octane Chronograph Watch", "price": 7200, "img": "titan6.jpg"}
],
  "Fastrack": [
  {"id": 178, "name": "Fastrack Tick Tock Quartz Analog Watch", "price": 4500, "img": "fastrack1.jpg"},
  {"id": 179, "name": "Fastrack Quartz Analog Strap Watch", "price": 3300, "img": "fastrack2.jpg"},
  {"id": 180, "name": "Men Fastrack Fastrack Exuberant Multifunction Black Dial Black Ss Strap Analog Watch", "price": 4400, "img": "fastrack3.jpg"},
  {"id": 205, "name": "Fastrack Reflex Play Smartwatch", "price": 5200, "img": "fastrack4.jpg"},
  {"id": 206, "name": "Fastrack Trendies Analog Watch", "price": 1300, "img": "fastrack5.jpg"},
  {"id": 207, "name": "Fastrack Limitless FS1 Smartwatch", "price": 2900, "img": "fastrack6.jpg"}
],
  "Police":[
  {"id": 181, "name": "Police Analog Black Dial Watch for Men", "price": 8000, "img": "police1.jpg"},
  {"id": 182, "name": "Malawi Watch Police for Men", "price": 8400, "img": "police2.jpg"},
  {"id": 183, "name": "Police Men's Neist Watch", "price": 13000, "img": "police3.jpg"},
  {"id": 208, "name": "Police Vibe Chronograph Watch", "price": 12000, "img": "police4.jpg"},
  {"id": 209, "name": "Police Men's Iconic Blue Dial Watch", "price": 15500, "img": "police5.jpg"},
  {"id": 210, "name": "Police Matrix Multifunction Watch", "price": 12500, "img": "police6.jpg"}
],
  "Firebolt": [
  {"id": 184, "name": "Fire-Boltt Talk Alpha Smartwatch", "price": 1300, "img": "firebolt1.jpg"},
  {"id": 185, "name": "Fire-Boltt Phoenix Pro Smartwatch", "price": 1600, "img": "firebolt2.jpg"},
  {"id": 186, "name": "Fire-Boltt Moonwatch 36.3mm AMOLED Display Wireless Charging", "price": 5000, "img": "firebolt3.jpg"},
  {"id": 211, "name": "Fire-Boltt Ninja Call Pro Plus", "price": 2000, "img": "firebolt4.jpg"},
  {"id": 212, "name": "Fire-Boltt Visionary Smartwatch", "price": 4500, "img": "firebolt5.jpg"},
  {"id": 213, "name": "Fire-Boltt Infinity Luxe Smartwatch", "price": 6000, "img": "firebolt6.jpg"}
],
  "Sonata": [
  {"id": 187, "name": "Sonata Men's Essentials Green Dial Twotoned Strap Analog Watch", "price": 2100, "img": "sonata1.jpg"},
  {"id": 188, "name": "Sonata Men's Quartz Analog Watch", "price": 1700, "img": "sonata2.jpg"},
  {"id": 189, "name": "Sonata Smart Plaid Quartz Analog Strap Watch", "price": 1500, "img": "sonata3.jpg"},
  {"id": 214, "name": "Sonata Sleek Silver Dial Watch", "price": 2300, "img": "sonata4.jpg"},
  {"id": 215, "name": "Sonata Classic Brown Strap Watch", "price": 1900, "img": "sonata5.jpg"},
  {"id": 216, "name": "Sonata Men's Blue Dial Stainless Steel Watch", "price": 2500, "img": "sonata6.jpg"}
]
}
}

def get_product_by_id(pid):
    for category, items in PRODUCTS.items():
        # If items is a dict (like Menswear,womenswear), loop through each brand's product list
        if isinstance(items, dict):
            for brand_products in items.values():
                for p in brand_products:
                    if p["id"] == pid:
                        return p
        # If items is a list (like Children Wear), loop directly
        elif isinstance(items, list):
            for p in items:
                if p["id"] == pid:
                    return p
    return None

# Context processor: inject cart count into all templates.
# This way, the navbar can always show how many items are in the cart.
@app.context_processor
def inject_cart_count():
    cart = session.get('cart', [])
    return {"cart_count": sum(item['qty'] for item in cart)}


# Routes (pages)

# Home page
@app.route('/')
def home():
    return render_template("home.html")

# Login page: handles both GET (show form) and POST (process login).
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            # Save user info in session
            session['user_id'] = user.id
            session['user_name'] = user.name
            flash("Logged in successfully.", "success")
            return redirect(url_for('home'))
        flash("Invalid credentials.", "danger")
    return render_template("login.html")

# Logout: clears session and returns to home.
@app.route('/logout')
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for('home'))

# Registration page: create a new user account.
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        if not name or not email or not password:
            flash("All fields are required.", "warning")
            return render_template("register.html")
        if User.query.filter_by(email=email).first():
            flash("Email already registered.", "warning")
            return render_template("register.html")
        user = User(name=name, email=email, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        flash("Registration successful. Please log in.", "success")
        return redirect(url_for('login'))
    return render_template("register.html")

# Category view: show products in a given category.
@app.route('/category/<string:category>')
def category_view(category):
    if category not in PRODUCTS:
        flash("Category not found.", "danger")
        return redirect(url_for('home'))
    return render_template("products.html", category=category, products=PRODUCTS[category])

# Add product to cart by ID.
@app.route('/add_to_cart/<int:pid>')
def add_to_cart(pid):
    # Require login
    if 'user_id' not in session:
        flash("Please log in to add items to your cart.", "warning")
        return redirect(url_for('login'))

    product = get_product_by_id(pid)
    if not product:
        flash("Product not found.", "danger")
        return redirect(url_for('home'))

    cart = session.get('cart', [])
    # If product already in cart, increase qty.
    for item in cart:
        if item['id'] == pid:
            item['qty'] += 1
            break
    else:
        # Otherwise, add new entry.
        cart.append({
            "id": product['id'],
            "name": product['name'],
            "price": product['price'],
            "qty": 1
        })
    session['cart'] = cart
    flash(f"Added {product['name']} to cart.", "success")
    return redirect(url_for('view_cart'))

# Cart page: shows items, subtotal, discount, and final total.
@app.route('/cart')
def view_cart():
    # Require login before showing cart
    if 'user_id' not in session:
        flash("Please log in to view your cart.", "warning")
        return redirect(url_for('login'))

    cart = session.get('cart', [])
    subtotal = sum(item['price'] * item['qty'] for item in cart)
    total_items = sum(item['qty'] for item in cart)

    # Simple discount rule: buy 2+ items → 10% off.
    discount = 0
    if total_items >= 2:
        discount = round(subtotal * 0.10, 2)
        flash("Discount applied: 10% off!", "success")

    final_total = round(subtotal - discount, 2)

    return render_template(
        "cart.html",
        cart=cart,
        subtotal=subtotal,
        discount=discount,
        final_total=final_total
    )
# Remove an item from cart.
@app.route('/remove_item/<int:pid>')
def remove_item(pid):
    cart = session.get('cart', [])
    cart = [item for item in cart if item['id'] != pid]
    session['cart'] = cart
    flash("Item removed.", "info")
    return redirect(url_for('view_cart'))

# Update quantity of a cart item.
@app.route('/update_qty/<int:pid>', methods=['POST'])
def update_qty(pid):
    qty = int(request.form.get('qty', 1))
    cart = session.get('cart', [])
    for item in cart:
        if item['id'] == pid:
            item['qty'] = max(1, qty)  # Prevent zero or negative qty.
            break
    session['cart'] = cart
    flash("Quantity updated.", "success")
    return redirect(url_for('view_cart'))

# Checkout: clears cart and shows success message.
@app.route('/checkout')
def checkout():
    session['cart'] = []
    flash("Order placed successfully!", "success")
    return redirect(url_for('home'))

# Offline store info page.
@app.route('/offline-store')
def offline_store():
    return render_template("offline_store.html")

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    # Check if user is logged in
    if 'user_id' not in session:
        flash("Please log in to submit feedback.", "warning")
        return redirect(url_for('login'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        # Validate fields
        if not name or not email or not message:
            flash("All fields are required.", "warning")
            return render_template("feedback.html")

        # Save feedback
        fb = Feedback(name=name, email=email, message=message)
        db.session.add(fb)
        db.session.commit()

        flash("Thank you for your feedback!", "success")
        return redirect(url_for('home'))

    # GET request → show feedback form
    return render_template("feedback.html")

# Menswear landing page: shows list of brands.
@app.route('/menswear')
def menswear():
    brands = list(PRODUCTS["Menswear"].keys())
    return render_template("menswear.html", brands=brands)

@app.route('/menswear/<string:brand>')
def menswear_brand(brand):
 # Show products for a specific menswear brand

    if brand in PRODUCTS["Menswear"]:
        items = PRODUCTS["Menswear"][brand]
        return render_template("brand.html", brand=brand, products=items)
    else:
        flash("Brand not found", "warning")
        return redirect(url_for('menswear'))

@app.route('/womenswear')
def womenswear():
    brands = list(PRODUCTS.get("Womenswear", {}).keys())
    return render_template("womenswear.html", brands=brands)

@app.route('/womenswear/<string:brand>')
def womenswear_brand(brand):
    # Show products for a specific womenswear brand
    if brand in PRODUCTS.get("Womenswear", {}):
        items = PRODUCTS["Womenswear"][brand]
        return render_template("womenswear_brand.html", brand=brand, items=items)
    else:
        flash("Brand not found", "warning")
        return redirect(url_for('womenswear'))

@app.route('/kidswear')
def kidswear():
    brands = list(PRODUCTS.get("Kidswear", {}).keys())
    return render_template("kidswear.html", brands=brands)

@app.route('/kidswear/<string:brand>')
def kidswear_brand(brand):
    # Show products for a specific kidswear brand
    if brand in PRODUCTS.get("Kidswear", {}):
        items = PRODUCTS["Kidswear"][brand]
        return render_template("kidswear_brand.html", brand=brand, items=items)
    else:
        flash("Brand not found", "warning")
        return redirect(url_for('kidswear'))

@app.route('/watches')
def watches():
    brands = list(PRODUCTS["watches"].keys())
    return render_template("watches.html", brands=brands)

@app.route('/watches/<string:brand>')
def watches_brand(brand):
 # Show products for a specific watches brand

    if brand in PRODUCTS["watches"]:
        items = PRODUCTS["watches"][brand]
        return render_template("watches_brand.html", brand=brand, products=items)
    else:
        flash("Brand not found", "warning")
        return redirect(url_for('watches'))

@app.context_processor
def inject_user():
    return dict(user_name=session.get("user_name", "Guest"))

if __name__ == "__main__":
    app.run(debug=True)