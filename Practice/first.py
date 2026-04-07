from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"name " : "Pratiksha" , "Age" : 20}

@app.get("/education")
def edu():
    return {"class " : "TE"}