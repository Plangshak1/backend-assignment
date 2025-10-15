from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

posts = {}

class Post(BaseModel):
    title: str
    content: str

@app.post("/posts", status_code=201)
def create_post(post: Post):
    post_id = len(posts) + 1
    posts[post_id] = post
    return {"id": post_id, "post": post}

@app.get("/posts/{post_id}", status_code=200)
def read_post(post_id: int):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return {"id": post_id, "post": posts[post_id]}

@app.put("/posts/{post_id}", status_code=200)
def update_post(post_id: int, updated_post: Post):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    posts[post_id] = updated_post
    return {"id": post_id, "post": updated_post}

@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    del posts[post_id]
    return None
 