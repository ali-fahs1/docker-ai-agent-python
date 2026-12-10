from fastapi import FastAPI

from contextlib import asynccontextmanager
from api.chat.routing import router as chat_router
import os
from api.db import init_db

@asynccontextmanager
async def lifespan(app:FastAPI):
    init_db()
    yield
    

app=FastAPI(lifespan=lifespan)
app.include_router(chat_router,prefix="/api/chats")
MY_PROJECT=os.environ.get("MY_API_KEY")

@app.get('/')
def read_index():
    return {'hello3':MY_PROJECT}