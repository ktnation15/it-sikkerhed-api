from fastapi import FastAPI
from . import routers

app = FastAPI(
    title="IT Sikkerhed API",
    description="Simpelt API til IT-sikkerheds tips og sårbarheder",
    version="1.0.0"
)

app.include_router(routers.router)

@app.get("/")
def read_root():
    return {"message": "Velkommen til IT Sikkerhed API. Gå til /docs for dokumentation."}
