import os
from fastapi import FastAPI
app = FastAPI()

@app.get("/", status_code=200)
def test_app():
    return {"message": "FinrixAI API is up and running!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)