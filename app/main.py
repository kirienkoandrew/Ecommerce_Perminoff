from fastapi import FastAPI

from app.routers.categories import router as categories_router
from app.routers.products import router as products_router
from app.routers.users import router as users_router

app = FastAPI(title="Магазин FastAPI", version="1.0.0")
app.include_router(categories_router)
app.include_router(products_router)
app.include_router(users_router)


@app.get("/")
async def root():
    return {"message": "Hello World"}