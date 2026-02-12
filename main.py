from fastapi import FastAPI
from routes import public, protected, auth_routes, pokemons

app = FastAPI(title="JWT Authentication API", version="1.0.0")

# Include routers
app.include_router(auth_routes.router, tags=["authentication"])
app.include_router(public.router, tags=["public"])
app.include_router(protected.router, tags=["protected"])
app.include_router(pokemons.router, tags=["pokemons"])

@app.get("/", tags=["root"])
async def root():
    """Root endpoint with API information"""
    return {
        "message": "FastAPI with JWT Authentication",
        "endpoints": {
            "open": ["/hei", "/kult"],
            "protected": ["/hemmelig"],
            "auth": ["/authenticate"]
        }
    }
