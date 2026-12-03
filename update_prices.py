import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from models import db, Product
from app import app


def update_product_prices():

    updated_prices = {
        "Wheat (1 kg)": 120,
        "Rice (1 kg)": 150,
        "Sorghum (1 kg)": 180,
        "Pearl Millet (1 kg)": 145,
        "Corn (1 kg)": 110
    }

    with app.app_context():

        products = db.session.execute(
            db.select(Product)
        ).scalars().all()

        for product in products:
            new_price = updated_prices.get(product.product_name)

            if new_price is not None:
                product.price = new_price

        db.session.commit()

        print("Product prices updated successfully.")


if __name__ == "__main__":
    update_product_prices()