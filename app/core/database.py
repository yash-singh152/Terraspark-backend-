from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from app.core.config import settings

from urllib.parse import urlparse, urlunparse, parse_qsl, urlencode

# Ensure the database URL uses the asyncpg driver
db_url = settings.DATABASE_URL
if db_url.startswith("postgresql://"):
    db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)

# Clean query parameters that cause issues with asyncpg
parsed = urlparse(db_url)
connect_args = {}

if parsed.query:
    params = parse_qsl(parsed.query)
    cleaned_params = []
    for k, v in params:
        if k in ("ssl", "sslmode", "channel_binding"):
            # Enable SSL if required by the query parameters
            if (k == "ssl" and v.lower() in ("true", "1")) or \
               (k == "sslmode" and v in ("require", "verify-ca", "verify-full")):
                connect_args["ssl"] = True
        else:
            cleaned_params.append((k, v))
    
    new_query = urlencode(cleaned_params)
    parsed = parsed._replace(query=new_query)
    db_url = urlunparse(parsed)
else:
    # Default to SSL=True for Neon databases if no query string is provided
    if "neon.tech" in db_url:
        connect_args["ssl"] = True

engine = create_async_engine(db_url, echo=False, pool_pre_ping=True, connect_args=connect_args)
SessionLocal = async_sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)

Base = declarative_base()

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as db:
        try:
            yield db
        finally:
            await db.close()
