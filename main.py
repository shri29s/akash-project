from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from Akash Supercloud!"}

@app.get("/ping")
def ping():
    return {"status": "ok"}

# Calculator endpoints
from fastapi import Query

@app.get("/add")
def add(a: float = Query(...), b: float = Query(...)):
    return {"result": a + b}

@app.get("/subtract")
def subtract(a: float = Query(...), b: float = Query(...)):
    return {"result": a - b}

@app.get("/multiply")
def multiply(a: float = Query(...), b: float = Query(...)):
    return {"result": a * b}

@app.get("/divide")
def divide(a: float = Query(...), b: float = Query(...)):
    if b == 0:
        return {"error": "Division by zero is not allowed."}
    return {"result": a / b}
