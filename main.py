from fastapi import FastAPI, Request
from sse_starlette.sse import EventSourceResponse
from google.cloud import firestore
import json
import asyncio

app = FastAPI()

db = firestore.Client()

jobs = [
    {
        "id": "1",
        "company": "Google",
        "title": "Cloud Intern",
        "location": "Remote",
        "url": "https://careers.google.com"
    },
    {
        "id": "2",
        "company": "Amazon",
        "title": "Data Engineer Intern",
        "location": "Seattle",
        "url": "https://amazon.jobs"
    },
    {
        "id": "3",
        "company": "Microsoft",
        "title": "AI Engineer Intern",
        "location": "Redmond",
        "url": "https://careers.microsoft.com"
    }
]

@app.get("/")
def root():
    return {"message": "ACC MCP Server Running"}

@app.get("/fetch_jobs")
async def fetch_jobs(keyword: str = ""):

    filtered = []

    for job in jobs:
        if keyword.lower() in job["title"].lower():
            filtered.append(job)

    return filtered

@app.post("/sync_pipeline")
async def sync_pipeline(request: Request):

    body = await request.json()

    doc_ref = db.collection("pipeline").document(body["id"])

    doc_ref.set(body)

    return {
        "status": "saved",
        "data": body
    }

@app.get("/list_pipeline")
async def list_pipeline():

    docs = db.collection("pipeline").stream()

    data = []

    for doc in docs:
        data.append(doc.to_dict())

    return data

@app.get("/events")
async def events():

    async def event_generator():

        while True:

            yield {
                "event": "message",
                "data": json.dumps({
                    "status": "streaming active"
                })
            }

            await asyncio.sleep(5)

    return EventSourceResponse(event_generator())