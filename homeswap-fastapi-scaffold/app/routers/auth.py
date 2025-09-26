from fastapi import APIRouter
router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup")
def signup():
    return {"token":"<jwt>", "user":{"id":"...","name":"New User","email":"user@example.com"}}

@router.post("/login")
def login():
    return {"token":"<jwt>", "user":{"id":"...","name":"Ava Example","email":"ava@example.com"}}

@router.post("/oauth/{provider}/callback")
def oauth(provider: str):
    return {"token":"<jwt>", "user":{"id":"...","name":"OAuth User","email":"oauth@example.com"}}
