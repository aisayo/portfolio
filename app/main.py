from fastapi import FastAPI

app = FastAPI(title="Portfolio")


@app.get("/")
def index():
    return {"message": "Hello, world"}


@app.get("/health")
def health():
    return {"status": "ok"}