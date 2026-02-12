import requests

def get_random_pokemon():
    """Fetch a random Pokémon from the PokeAPI"""
    response = requests.get("https://pokeapi.co/api/v2/pokemon?limit=1000")
    if response.status_code == 200:
        pokemons = response.json().get("results", [])
        if pokemons:
            import random
            return random.choice(pokemons)
    return None