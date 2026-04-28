from fastapi import FastAPI
from services.passWord import check_password_strength


app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/check-password")
async def check_password(password: str):
    strength_message = check_password_strength(password)
    return {"password": password, "strength": strength_message}