from pathlib import Path
from fastapi.staticfiles import StaticFiles

from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession

from .config import settings
from .db.base import Base
from .db.database import async_engine, get_async_db
from .genai.genai_script import get_response
from .models.message import Message
from .schemas.message import ChatRequest

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    lifespan=lifespan
)

PROJECT_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = PROJECT_DIR / "frontend"



app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/")
async def chat_endpoint(
    payload: ChatRequest,
    db: AsyncSession = Depends(get_async_db),
):
    db.add(Message(role="user", content=payload.message, model=settings.ai_models[0]))
    try:
        answer = await get_response(payload.message)
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    db.add(Message(role="assistant", content=answer, model=settings.ai_models[0]))
    await db.commit()

    return {"answer": answer}

app.mount(
    "/ui",
    StaticFiles(directory=FRONTEND_DIR, html=True),
    name="frontend",
)
