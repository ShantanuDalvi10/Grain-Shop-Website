from models import Product,db
from app import app

def add_grains():
    print("Database type:", db.engine.dialect.name)

    if db.session.execute(db.select(Product)).first():
        print("Products already exist. Nothing added.")
        return
    wheat = Product(product_name="Wheat (1 kg)",image_url="static/images/wheat.png",price=30,stock=50)
    rice = Product(product_name="Rice (1 kg)", image_url="static/images/rice.jpg", price=45, stock=40)
    sorghum = Product(product_name="Sorghum (1 kg)", image_url="static/images/sorghum.png", price=40, stock=25)
    pearl_millet = Product(product_name="Pearl Millet (1 kg)", image_url="static/images/perl-millet.png", price=35, stock=20)
    corn = Product(product_name="Corn (1 kg)", image_url="static/images/corn.jpg", price=25, stock=70)

    db.session.add_all([wheat,rice,sorghum,pearl_millet,corn])
    db.session.commit()
    print("All 5 items added.")

if __name__=="__main__":
    with app.app_context():
        add_grains()
