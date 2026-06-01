from fastapi import FastAPI
import json 

app = FastAPI()

def load_data():
    with open ("patient.json","r") as f:
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return {"message": "hello world from fastapi! "}

@app.get("/about")
def about():
    return {"message": "this is a simple fastapi application to demonstrate how to use fastapi with docker and kubernetes."}


@app.get("/patients")
def get_patients():
    data = load_data()
    return data