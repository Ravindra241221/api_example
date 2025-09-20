from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/add")
def add(x,y):
    return int(x)+int(y)

@app.get("/subtract")
def subtract(a, b):
    return int(a)-int(b)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9321)

