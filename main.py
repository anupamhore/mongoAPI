import os

from bson import ObjectId
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

mongo_uri = os.getenv("MONGO_URI")


client = AsyncIOMotorClient(mongo_uri)
db = client["euron"]
collection = db["euron_coll"]


class EuronData(BaseModel):
    name: str
    phone: int
    city: str
    course: str


@app.get("/", response_class=HTMLResponse)
def read_root():
    """It should show a welcome HTML page"""
    html_content = """<!DOCTYPE html>
<html>
<head>
    <title>Welcome to Euron API</title>
</head>
<body>
    <h1>Welcome to the Euron API!</h1>
</body>
</html>"""
   # render HTML in the page
    return HTMLResponse(content=html_content, status_code=200)




@app.post("/euron/insert")
async def euron_data_helper(euron_data: EuronData):
    result = await collection.insert_one(euron_data.dict())
    return {
        "message": "Data inserted successfully",
        "id": str(result.inserted_id)
    }

@app.get("/euron/getAll")
async def get_all_euron_data():
    cursor = collection.find({})
    data = []
    async for document in cursor:
        document["_id"] = str(document["_id"])
        data.append(document)
    return data


     


