# FastAPI JWT Authentication API

## Overview
FastAPI med JWT autentisering

## Setup

1. Install dependencies:
```bash
python -m pip install -r requirements.txt
```

2. Run the server:
```bash
python -m uvicorn main:app --reload --port 8000
```

## Endepunkter

### Åpne endepunkter (Trenger ikke noe autentisering)
- `GET /` - API informasjon
- `GET /hei` - Svarer bare med en hei melding
- `GET /kult` - Svarer bare med en kult! melding

### Autentisering
- `POST /authenticate` - Send inn brukernavn / passord for å få et gyldig token tilbake
  - Request body: `{"token": "your_base64_token"}`
  - Returns: `{"access_token": "jwt_token", "token_type": "bearer"}`

### Beskyttet endepunkt (Bruker jwt_token man får tilbake i forrige spørring)
- `GET /hemmelig` - Endepunkt som krever autentisering
  - Legg til: `Authorization: Bearer <jwt_token>` i request header

## Eksempel

### 1. Test åpne endepunkter:
```bash
curl http://localhost:8000/hei
curl http://localhost:8000/kult
```

### 2. Get JWT token:
```bash
curl -X POST http://localhost:8000/authenticate \
  -H "Content-Type: application/json" \
  -d '{"token": "dXNlcjE6cGFzc3dvcmQxMjM="}'
```
^Tokenet ovenfor er allerede generert, men optimalt sett burde du gi tredjeparten et brukernavn og et passord som du base64 encoder til en verdi (token i eksempelet ovenfor)

Du får da tilbake:
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

### 3. Test beskytta endepunkt:
```bash
curl http://localhost:8000/hemmelig \
  -H "Authorization: Bearer <eyJhbGc... fra forrige spørring>"
```

## Hvordan autentisering funker i dette eksempelet

1. Noen sender en base64 encodet token til `/authenticate`
2. Server sjekker om tokenet ligger i json fila (gadd ikke sette opp en faktisk database) `auth_tokens.json`
3. Hvis den matcher et token i den, gi en signert JWT (JSON Web Token) tilbake 
4. Brukeren sender med JWT i Authorization header når de skal gjøre spørringer mot nedstengte endepunkter
5. Serveren sjekker at JWTen er gyldig hver gang du sender en forespørsel til et nedstengt endepunkt

## Legge til flere tokens 

Edit `auth_tokens.json` og legg til et nytt token

```json
{
  "valid_tokens": {
    "base64_token_her": {
      "user_id": "user1",
      "username": "username1"
    },
    "base64_token_her2": {
        "user_id": "user2",
        "username": "kjip_partner"
    }
  }
}
```

## Token info

- **Default test token**: `dXNlcjE6cGFzc3dvcmQxMjM=` (base64 encoded "user1:password123")
- **JWT expiration**: 30 minutter, så må man reautentisere og få en ny en, kan endres fritt
- **Algorithm**: RS256 (RSA with SHA-256)
- **Keys**: Ligger i `keys.py`, brukes for å signere JWT

## Mappestruktur

```
.
├── main.py              # FastAPI application entry point
├── auth.py              # Authentication og JWT utilities
├── keys.py              # Nøkkel for å signere JWT
├── auth_tokens.json     # Gyldige tokens
├── requirements.txt     # Python dependencies
├── routes/              # Route handlers (litt dårlig inndelt)
│   ├── __init__.py      # Routes package initialization
│   ├── auth_routes.py   # Authentication endepunkt
│   ├── pokemons.py      # Pokemon funksjoner (/randompokemon)
│   ├── public.py        # Åpne endepunkter (/hei, /kult)
│   └── protected.py     # Beskyttet endepunkt (/hemmelig)
├── functions/           # Hjelpefunksjoner
│   ├── __init__.py      # Functions package initialization
│   └── getPokemons.py   # Henter random pokemon fra PokeAPI
└── README.md            # Denne filen
```
