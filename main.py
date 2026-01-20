from fastapi import FastAPI, Query
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/health_check")
def ping():
    return {"result":"Mohith endpoint is healthy"}


@app.get("/get_data")
async def getData():
    return {"result": "Fetched Data Successfully"}

@app.get("/get_real_data")
async def get_Data(city: str = Query (..., description="City name")):
    url = "https://api.weatherapi.com/v1/current.json"
    key = os.getenv("API_Key")

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(url, params={"key": key, "query": city})

        response.raise_for_status()

        return{
            "status": "success",
            "city": city,
            "data": response.json()
        }
    except httpx.HTTPError as error:
        return{
            "status": "error",
            "message": str(error)
        }
