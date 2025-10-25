from fastapi import APIRouter, Body
from services.shopify_client import filter_products, update_templates

router = APIRouter()

@router.post("/filter")
def filter_products_route(data: dict = Body(...)):
    return filter_products(data)

@router.post("/update")
def update_templates_route(data: dict = Body(...)):
    return update_templates(data)
