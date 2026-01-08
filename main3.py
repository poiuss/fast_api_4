from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import Response
from pydantic import BaseModel

app = FastAPI()

app.mount("/public", StaticFiles(directory="public"), name="public")

class Data(BaseModel):
    text: str

@app.post("/")
def root(data: Data):
    return data.text

@app.get("/favicon.ico")
def favicon():
    return Response(status_code=204)

@app.get("/.well-known/appspecific/com.chrome.devtools.json")
def chrome_devtools():
    return Response(status_code=204)