# Test Patike Sajt — patike-price-compare

Test Patike Sajt — projekat za poređenje cena patika u Srbiji (Next.js + FastAPI + SQLite)

## Sadržaj
- `backend/` — FastAPI backend, SQLite, scraper za Sport Vision (requests + BeautifulSoup)
- `frontend/` — Next.js dark-themed frontend
- `docker-compose.yml` — opciono

## Pokretanje lokalno

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate    # na Windows: .venv\Scripts\activate
pip install -r requirements.txt
# ako koristiš playwright: playwright install
./run.sh
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:3000  
Backend: http://localhost:8000

## Kako postaviti na GitHub (lokalno)
1. Napravi repo na GitHub (javnu): `patike-price-compare`
2. Lokalno:
```bash
git init
git add .
git commit -m "Initial commit — Test Patike Sajt"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/patike-price-compare.git
git push -u origin main
```
