from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import auth, templates, products

app = FastAPI(title="Bulk Template Changer", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/auth")
app.include_router(templates.router, prefix="/api/templates")
app.include_router(products.router, prefix="/api/products")

@app.get("/")
def root():
    return {"message": "Bulk Template Changer API Running"}
