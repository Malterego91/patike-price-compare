from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import db, models, crud
from .scrapers.scraper_sportvision import search_sportvision
import uvicorn

app = FastAPI(title="Test Patike Sajt API")

models.Base.metadata.create_all(bind=db.engine)

def get_db():
    dbs = db.SessionLocal()
    try:
        yield dbs
    finally:
        dbs.close()

@app.get('/api/search')
def search(q: str, database: Session = Depends(get_db)):
    norm = q.lower().strip()
    sv = search_sportvision(q)
    shop = crud.get_or_create_shop(database, 'Sport Vision', 'https://www.sportvision.rs')
    results = []
    for item in sv:
        normalized = item['title'].lower()
        product = crud.create_product_if_missing(database, item['title'], normalized, brand=None)
        if item.get('price') is not None:
            crud.add_price(database, product, shop, item['price'], item['url'])
            results.append({'shop': 'Sport Vision', 'price': item['price'], 'url': item['url']})
    db_results = crud.search_prices(database, norm)
    combined = results + db_results
    return {'query': q, 'results': combined}

if __name__ == '__main__':
    uvicorn.run('app.main:app', host='0.0.0.0', port=8000, reload=True)
