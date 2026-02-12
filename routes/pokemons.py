from fastapi import APIRouter
from functions.getPokemons import get_random_pokemon

router = APIRouter()

@router.get("/randompokemon")
async def randompokemon():
    pokemon = get_random_pokemon()
    return {"pokemon": pokemon}