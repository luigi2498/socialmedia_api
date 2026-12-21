from fastapi import APIRouter, HTTPException
from models.post import Comment, CommentIn, UserPost, UserPostIn, UserPostWithComments

# Router initialization
router = APIRouter()

# Database simulation
post_table = {}
comment_table = {}

def find_post(post_id: int):
    return post_table.get(post_id)

# Endpoints
@router.get("/", status_code=200)
async def health_check():
    return {"message": "Hello, World!"}

@router.get("/posts", response_model=list[UserPost])
async def get_all_posts():
    return list(post_table.values())

@router.post("/post", response_model=UserPost, status_code=201)
async def create_post(post: UserPostIn):
    data = post.model_dump()                    # Store the incoming data as a dictionary
    last_record_id = len(post_table)            # Get the current number of records
    new_post = {**data, "id": last_record_id}   # Create a new post with an ID
    post_table[last_record_id] = new_post       # Store the new post in the table
    return new_post                             # Return the newly created post

@router.post("/comment", response_model=Comment, status_code=201)
async def create_comment(comment: CommentIn):
    post = find_post(comment.post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    data = comment.model_dump()
    last_record_id = len(comment_table)
    new_comment = {**data, "id": last_record_id}
    comment_table[last_record_id] = new_comment
    return new_comment

@router.get("/post/{post_id}/comments", response_model=list[Comment])
async def get_comments_on_post(post_id: int):
    return [
        comment for comment in comment_table.values() if comment["post_id"] == post_id
    ]

@router.get("/post/{post_id}", response_model=UserPostWithComments)
async def get_post_with_comments(post_id: int):
    post = find_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return{"post": post, "comments": await get_comments_on_post(post_id)}