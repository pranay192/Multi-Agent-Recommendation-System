from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import sqlite3, ast

from Agents.customeragent import CustomerAgent
from Agents.recommendationagent import RecommendationAgent
from Agents.behaviouragent import BehaviorAgent  # ensure filename matches

DB_PATH = "Data/ecommerce.db"

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

def search_products(q: str, limit: int = 50):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT * FROM products
            WHERE Category LIKE ? OR Subcategory LIKE ? OR Brand LIKE ?
            LIMIT ?
        """, (f"%{q}%", f"%{q}%", f"%{q}%", limit))
        return cur.fetchall()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={})

@app.get("/recommend", response_class=HTMLResponse)
async def recommend_page(request: Request):
    return templates.TemplateResponse(request=request, name="recommend.html", context={})

@app.post("/recommend/run", response_class=HTMLResponse)
async def recommend_run(request: Request, customer_id: str = Form(...)):
    recs = RecommendationAgent().recommend_to_customer(customer_id.strip())
    return templates.TemplateResponse(
        request=request, name="partials/recommendations.html",
        context={"recs": recs}
    )

@app.get("/customer/{customer_id}", response_class=HTMLResponse)
async def customer_page(request: Request, customer_id: str):
    profile = CustomerAgent(customer_id).get_customer_profile()
    browsing_freq = {}
    if profile and profile[8]:
        try:
            lst = ast.literal_eval(profile[8])
            if isinstance(lst, list):
                browsing_freq = {c: lst.count(c) for c in set(lst)}
        except Exception:
            browsing_freq = {}
    return templates.TemplateResponse(
        request=request, name="customer.html",
        context={"customer_id": customer_id, "profile": profile, "browsing_freq": browsing_freq}
    )

@app.post("/customer/summary", response_class=HTMLResponse)
async def customer_summary(request: Request, customer_id: str = Form(...)):
    summary = BehaviorAgent(customer_id.strip()).get_customer_behavior_summary()
    return templates.TemplateResponse(
        request=request, name="partials/summary.html",
        context={"summary": summary}
    )

@app.post("/search", response_class=HTMLResponse)
async def search(request: Request, q: str = Form(...)):
    results = search_products(q.strip())
    return templates.TemplateResponse(
        request=request, name="partials/search_results.html",
        context={"results": results}
    )
