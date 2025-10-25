from fastapi import APIRouter, Request
import os, requests

router = APIRouter()

SHOPIFY_API_KEY = os.getenv("SHOPIFY_API_KEY")
SHOPIFY_SECRET = os.getenv("SHOPIFY_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI", "https://yourapp.com/auth/callback")

@router.get("/")
def auth_start(shop: str):
    scopes = "read_products,write_products,read_themes"
    redirect = f"https://{shop}/admin/oauth/authorize?client_id={SHOPIFY_API_KEY}&scope={scopes}&redirect_uri={REDIRECT_URI}"
    return {"auth_url": redirect}

@router.get("/callback")
def auth_callback(shop: str, code: str):
    token_url = f"https://{shop}/admin/oauth/access_token"
    data = {
        "client_id": SHOPIFY_API_KEY,
        "client_secret": SHOPIFY_SECRET,
        "code": code
    }
    res = requests.post(token_url, data=data)
    token = res.json().get("access_token")
    return {"access_token": token}
