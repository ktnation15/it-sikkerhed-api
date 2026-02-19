from fastapi import FastAPI
from . import routers, user_routers, auth
#    Hovedfil for FastAPI-applikationen, der inkluderer routere og initialiserer admin-brugeren ved opstart.
app = FastAPI(
    title="IT Sikkerhed API (med Auth)",
    description="REST API til IT-sikkerheds tips med JWT authorization",
    version="1.1.0"
)
# Inkluderer routere for både item management og user management.
app.include_router(routers.router)
app.include_router(user_routers.router)
# Initialiserer admin-brugeren ved opstart, hvis ingen brugere findes.
@app.on_event("startup")
def startup_event():
    auth.initialize_admin()
#    Root endpoint for at bekræfte at API'en kører.
@app.get("/")
def read_root():
    return {"message": "Velkommen til IT Sikkerhed API. Gå til /docs for dokumentation."}
