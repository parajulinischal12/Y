from fastapi import FastAPI, File, UploadFile , Depends , Form
# from src.schemas import PostCreate, PostResponse
from src.db import Post , create_db_and_tables , get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select
from typing import Any
from src.images import imagekit



@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

#Initializing the application

app = FastAPI(lifespan = lifespan)

@app.post("/upload")
async def upload_file(
  file: UploadFile = File(...),
  caption:str = Form(""),
  session: AsyncSession = Depends(get_async_session)
    
):
  post = Post( # creating the post
    caption = caption,
    url = "dummy url",
    file_type = "photo",
    file_name = "dummy name"
  )
  session.add(post) # adding in to the database
  await session.commit() # Commiting/saving the data in the database
  await session.refresh(post)
  return post

@app.get("/feed")
async def get_feed(
   session : AsyncSession = Depends(get_async_session)
):

   result = await session.execute(select(Post).order_by(Post.created_at.desc()))
   posts = result.scalars().all()

   posts_data : Any = []
   for post in posts:
      posts_data.append(
         {
            "id": str(post.id),
            "caption": post.caption,
            "url": post.url,
            "file_type": post.file_type,
            "file_name": post.file_name,
            "created_at": post.created_at.isoformat()
         }
      )

   return {"posts": posts_data}