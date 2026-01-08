from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

@app.get("/api/data")
def data():
    return {
        "status": "success",
        "message": "데이터 조회 성공",
        "user": {
            "name": "지수",
            "age": 20,
            "gender": "여자"
        },
        "items": [
            {"id": 1, "name": "사과", "price": 1000},
            {"id": 2, "name": "바나나", "price": 1500},
            {"id": 3, "name": "딸기", "price": 3000}
        ],
        "count": 3
    }

# ⬇️ API 정의 다음에 mount
app.mount("/", StaticFiles(directory="public", html=True), name="public")