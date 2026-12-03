# from models import Product,db
# from app import app
#
# def add_grains():
#     print("Database type:", db.engine.dialect.name)
#
#     if db.session.execute(db.select(Product)).first():
#         print("Products already exist. Nothing added.")
#         return
#     wheat = Product(product_name="Wheat (1 kg)",image_url="images/wheat.png",price=30,stock=50)
#     rice = Product(product_name="Rice (1 kg)", image_url="images/rice.jpg", price=45, stock=40)
#     sorghum = Product(product_name="Sorghum (1 kg)", image_url="images/sorghum.png", price=40, stock=25)
#     pearl_millet = Product(product_name="Pearl Millet (1 kg)", image_url="images/perl-millet.png", price=35, stock=20)
#     corn = Product(product_name="Corn (1 kg)", image_url="images/corn.jpg", price=25, stock=70)
#
#     db.session.add_all([wheat,rice,sorghum,pearl_millet,corn])
#     db.session.commit()
#     print("All 5 items added.")
#
# if __name__=="__main__":
#     with app.app_context():
#         add_grains()

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models import db,Product
from app import app

def add_grains():
    with app.app_context():

        products = db.session.execute(
            db.select(Product)
        ).scalars().all()

        correct_image_paths = {
            "Wheat (1 kg)": "images/wheat.png",
            "Rice (1 kg)": "images/rice.jpg",
            "Sorghum (1 kg)": "images/sorghum.png",
            "Pearl Millet (1 kg)": "images/perl-millet.png",
            "Corn (1 kg)": "images/corn.jpg"
        }

        for product in products:
            if product.product_name in correct_image_paths:
                product.image_url = correct_image_paths[product.product_name]

        db.session.commit()
        print("Product image paths updated.")

if __name__ == "__main__":
    add_grains()
