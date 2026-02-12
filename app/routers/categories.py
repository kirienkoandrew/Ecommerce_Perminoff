from fastapi import APIRouter, Depends, HTTPException, status

from sqlalchemy import select, update

from app.models.categories import Category as CategoryModel
from app.schemas import Category as CategorySchema, CategoryCreate

from sqlalchemy.ext.asyncio import AsyncSession # асинхронная сессия

from app.db_depends import get_async_db



router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/", response_model=list[CategorySchema])
async def get_all_categories(db: AsyncSession = Depends(get_async_db)):
    """Возвращает список всех категорий"""
    stmt = select(CategoryModel).where(CategoryModel.is_active == True)
    result = await db.scalars(stmt)
    categories = result.all()
    return categories


@router.post("/", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
async def create_category(category: CategoryCreate, db: AsyncSession = Depends(get_async_db)):
    """Эндпоинт создания категории"""
    # Если указан parent.id
    if category.parent_id is not None:
        stmt = select(CategoryModel).where(CategoryModel.id == category.parent_id,
                                           CategoryModel.is_active == True)
        result = await db.scalars(stmt)
        parent = result.first()
        if parent is None:
            raise HTTPException(status_code=400, detail='Parent not found')
    # Создание категории
    db_category = CategoryModel(**category.model_dump())
    db.add(db_category)
    await db.commit()
    return db_category


@router.put("/{id}", status_code=status.HTTP_200_OK)
async def update_category(category_id: int, category: CategoryCreate, db: AsyncSession = Depends(get_async_db)):
    """Эндпоинта редактирования категории"""
    # проверка существования категории
    stmt = select(CategoryModel).where(CategoryModel.id == category_id, CategoryModel.is_active == True)
    db_all_categories = await db.scalars(stmt)
    db_category = db_all_categories.first()

    if db_category is None:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    # проверка существования parent_id
    if category.parent_id is not None:
        parent_stmt = select(CategoryModel).where(CategoryModel.id == category.parent_id,
                                                  CategoryModel.is_active == True)
        parent_result = await db.scalars(parent_stmt)
        parent = parent_result.first()
        if parent is None:
            raise HTTPException(status_code=400, detail='Parent not found')
    update_data = category.model_dump(exclude_unset=True)

    await db.execute(update(CategoryModel).where(CategoryModel.id == category_id).values(**update_data))
    await db.commit()
    return db_category


@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def delete_category(category_id: int, db: AsyncSession = Depends(get_async_db)):
    """Эндпоинт удаления категории, is_active = False, т.о. Не отображается, при этом, фактически не удаляется"""
    stmt = select(CategoryModel).where(CategoryModel.id == category_id, CategoryModel.is_active == True)
    category_all = await db.scalars(stmt)
    category = category_all.first()
    if category is None:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")

    await db.execute(update(CategoryModel).where(CategoryModel.id == category_id).values(is_active=False))
    await db.commit()
    return {"status": "OK", "message": f'Category {category_id} was deleted'}