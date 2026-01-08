# 서버에서 사칙연산 계산기 구현
# PathParam으로 /연산자/항1/항2
# 우아한 URL

from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

# 계산기 화면(HTML) 보여주기
@app.get("/")
def home():
    return FileResponse("public/parameter.html")

# Path Parameter 사칙연산
@app.get("/plus/{a}/{b}")
def plus(a: int, b: int):
    print("더하기 결과=>", a, b, a + b)
    return a + b


@app.get("/min/{a}/{b}")
def minus(a: int, b: int):
    print("빼기 결과=>", a, b, a - b)
    return a - b


@app.get("/mult/{a}/{b}")
def mult(a: int, b: int):
    print("곱하기 결과=>", a, b, a * b)
    return a * b


@app.get("/div/{a}/{b}")
def div(a: int, b: int):
    print("나누기 결과=>", a, b, a / b)
    return a / b