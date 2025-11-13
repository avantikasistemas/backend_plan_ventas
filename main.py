from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Config.db import BASE, engine
from Middleware.get_json import JSONMiddleware
from Middleware.auth_middleware import verify_jwt_middleware
from Router.Login import login_router
from Router.Ventas import ventas_router
from pathlib import Path

route = Path.cwd()
app = FastAPI()
app.title = "Avantika Plan de Ventas"
app.version = "0.0.1"

# Middlewares en orden
app.add_middleware(JSONMiddleware)
app.middleware("http")(verify_jwt_middleware)  # Middleware de autenticación JWT
app.add_middleware(
    CORSMiddleware,allow_origins=["*"],  # Permitir todos los orígenes; para producción, especifica los orígenes permitidos.
    allow_credentials=True,
    allow_methods=["*"],  # Permitir todos los métodos; puedes especificar los métodos permitidos.
    allow_headers=["*"],  # Permitir todos los encabezados; puedes especificar los encabezados permitidos.
)

# Routers
app.include_router(login_router, prefix="/api")
app.include_router(ventas_router, prefix="/api")

BASE.metadata.create_all(bind=engine)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8011,
        reload=True
    )
