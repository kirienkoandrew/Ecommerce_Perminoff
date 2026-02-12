
################ синхронная база sqlite #################
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Строка подключения для SQLite
DATABASE_URL = "sqlite:///ecommerce.db"
# Строка подключения для postgresql
# DATABASE_URL = "postgresql+psycopg2://username:password@localhost:5432/dbname"

# Создаём Engine
engine = create_engine(DATABASE_URL, echo=True)  # echo=True включение логирования

# Настраиваем фабрику сеансов
# SessionLocal — это фабрика, а не сам сеанс.
# Она создаёт новые экземпляры сеансов (Session) при вызове, например, session = SessionLocal().
SessionLocal = sessionmaker(bind=engine)

################ добавляем асинхронное подключение ###############

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase


# Строка подключения для PostgreSQl
DATABASE_URL = "postgresql+asyncpg://db_user:password@localhost:5432/tmp"

# Создаём Engine
async_engine = create_async_engine(DATABASE_URL, echo=True)

# Настраиваем фабрику сеансов
async_session_maker = async_sessionmaker(async_engine, expire_on_commit=False, class_=AsyncSession)


# Определяем базовый класс для моделей
class Base(DeclarativeBase):  # New
    pass
