from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .db import Base
import datetime

class Shop(Base):
    __tablename__ = 'shops'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    base_url = Column(String)

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    normalized = Column(String, index=True)
    brand = Column(String, index=True)

class Price(Base):
    __tablename__ = 'prices'
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey('products.id'))
    shop_id = Column(Integer, ForeignKey('shops.id'))
    price = Column(Integer)
    currency = Column(String, default='RSD')
    url = Column(String)
    scraped_at = Column(DateTime, default=datetime.datetime.utcnow)

    product = relationship('Product')
    shop = relationship('Shop')
