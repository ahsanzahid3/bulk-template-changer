from fastapi import APIRouter
from services.theme_service import get_theme_templates

router = APIRouter()

@router.get("/")
def list_templates(shop: str):
    """Return available product templates from active theme"""
    templates = get_theme_templates(shop)
    return {"templates": templates}
