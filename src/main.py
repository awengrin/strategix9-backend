from fastapi import FastAPI

app = FastAPI(title="Strategix9 Backend Seed")

@app.get("/")
def read_root():
    return {"status": "OK", "message": "Strategix9 backend seed is running"}