from models import db,Product

def get_all_products():
    """This is used to get all products in the product table to display
    them on dashboard."""
    return db.session.execute(
        db.select(Product).order_by(Product.id.asc())
    ).scalars().all()