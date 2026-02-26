import requests
from bs4 import BeautifulSoup
import re

BASE_SEARCH = 'https://www.sportvision.rs/search'

def parse_price(text):
    nums = re.sub('[^0-9]', '', text)
    return int(nums) if nums else None

def search_sportvision(query):
    params = {'q': query}
    try:
        r = requests.get(BASE_SEARCH, params=params, timeout=15, headers={'User-Agent':'Mozilla/5.0'})
        if r.status_code != 200:
            return []
        soup = BeautifulSoup(r.text, 'html.parser')
        items = soup.select('.product-item')
        out = []
        for it in items[:8]:
            title_el = it.select_one('.product-title')
            price_el = it.select_one('.price')
            link = it.select_one('a')
            if not title_el or not price_el or not link:
                continue
            title_text = title_el.get_text(strip=True)
            price_val = parse_price(price_el.get_text())
            url = link['href']
            out.append({'title': title_text, 'price': price_val, 'url': url})
        return out
    except Exception:
        return []
