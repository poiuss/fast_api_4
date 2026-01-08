from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# public 폴더(HTML/CSS/JS) 서빙
app.mount("/public", StaticFiles(directory="public", html=True), name="public")

# 계산기 화면
@app.get("/")
def home():
    return FileResponse("public/parameter.html")


@app.get("/plus/{a}/{b}")
def plus(a: int, b: int):
    print("더하기 결과=>", a, b, a + b)
    return a + b


@app.get("/min/{a}/{b}")
def minus(a: int, b: int):
    print("빼기 결과=>", a, b, a - b)
    return a - b


@app.get("/mult/{a}/{b}")
def multiply(a: int, b: int):
    print("곱하기 결과=>", a, b, a * b)
    return a * b


@app.get("/div/{a}/{b}")
def divide(a: int, b: int):
    if b == 0:
        # 도전3: 0으로 나누기 예외(400 + detail)
        raise HTTPException(status_code=400, detail="0으로 나눌 수 없습니다.")
    print("나누기 결과=>", a, b, a / b)
    return a / b