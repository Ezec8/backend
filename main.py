from fastapi import FastAPI

app = FastAPI()


@app.get("/api/notes/")
def get_notes():
    return {"Hello": "World"}