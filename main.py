from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import FastAPI, Form

app = FastAPI()

class Message(BaseModel):
    text: str
    
class Name(BaseModel):
    name: str
    
class LoginData(BaseModel):
    username: str
    password: str
    age: int
    role: str

@app.get("/")
def root(message: str = "hello"):
    return {
        "message": message,
        "message length": len(message)
    }

@app.post("/echo")
def echo(msg: Message):
    return {
        "received_text": msg.text,
        "length": len(msg.text)
    }

@app.post("/reverse")
def reverse(msg: Message):
    return {
        "reversed": msg.text[::-1]
    }    

@app.post("/bancheck")
def bancheck(msg: Message):
    banned = ["바보"]  # 금칙어 목록
    ok = True
    for word in banned:
        if word in msg.text:
            ok = False
            break
    return {"ok": ok}

@app.post("/hello")
def hello(data: Name):
    return {"message": f"안녕하세요 {data.name}님!"}

@app.post("/login")
def login(
    username: str = Form(...),
    password: str = Form(...),
    age: int = Form(...),
    role: str = Form(...)
):
    return {
        "username": username,
        "age": age,
        "role": role,
        "password_length": len(password)
    }

@app.post("/login-json")
def login_json(data: LoginData):
    return {
        "username": data.username,
        "age": data.age,
        "role": data.role,
        "password_length": len(data.password)
    }