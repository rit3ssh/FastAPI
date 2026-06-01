from fastapi import FastAPI,Path,Query,HTTPException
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


@app.get("/patients/{patient_id}")
def get_patient(patient_id:str =Path(..., description="The ID of the patient to retrieve", example="P002")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")


@app.get("/sort_patients")
def sort_patients(sort_by: str = Query(..., description="sort on the basis of height,weight or bmi"),
                  order: str = Query("asc", description="sort order: asc or desc")):
    data = load_data()
    if sort_by not in ["height", "weight", "bmi"]:
        raise HTTPException(status_code=400, detail="Invalid sort_by value. Must be 'height', 'weight', or 'bmi'.")
    
    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order value. Must be 'asc' or 'desc'.")
    sort_order = True if order == "desc" else False
    sorted_patients = sorted(data.values(), key=lambda x: x[sort_by], reverse=sort_order)
    return sorted_patients