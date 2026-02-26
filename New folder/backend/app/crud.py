from sqlalchemy.orm import Session
from . import models

def get_or_create_shop(db: Session, name: str, base_url: str):
    shop = db.query(models.Shop).filter(models.Shop.name==name).first()
    if not shop:
        shop = models.Shop(name=name, base_url=base_url)
        db.add(shop); db.commit(); db.refresh(shop)
    return shop

def create_product_if_missing(db: Session, title: str, normalized: str, brand: str=None):
    p = db.query(models.Product).filter(models.Product.normalized==normalized).first()
    if not p:
        p = models.Product(title=title, normalized=normalized, brand=brand)
        db.add(p); db.commit(); db.refresh(p)
    return p

def add_price(db: Session, product, shop, price_val: int, url: str):
    from datetime import datetime
    pr = models.Price(product_id=product.id, shop_id=shop.id, price=price_val, url=url, scraped_at=datetime.datetime.utcnow())
    db.add(pr); db.commit(); db.refresh(pr)
    return pr

def search_prices(db: Session, normalized_query: str):
    prods = db.query(models.Product).filter(models.Product.normalized.contains(normalized_query)).all()
    results = []
    for p in prods:
        prices = db.query(models.Price).filter(models.Price.product_id==p.id).order_by(models.Price.scraped_at.desc()).all()
        for pr in prices:
            results.append({'shop': pr.shop.name, 'price': pr.price, 'currency': pr.currency, 'url': pr.url, 'scraped_at': pr.scraped_at})
    return results
