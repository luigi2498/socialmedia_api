from pydantic import BaseModel

# Post models
class UserPostIn(BaseModel):
    body: str

class UserPost(UserPostIn):
    id: int

# Comment models
class CommentIn(BaseModel):
    body: str
    post_id: int

class Comment(CommentIn):
    id: int

# UserPost with comments model
class UserPostWithComments(BaseModel):
    post: UserPost
    comments: list[Comment]

# {
#     "post": {"id": 0, "body": "My post"},
#     "comments": [{"id": 2, "post_id": 0, "body": "My comment"}]
# }