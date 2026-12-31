from fastapi import FastAPI
app=FastAPI(title="PharmaFlow API",
            description="Pharmacy management API",
            version="1.0")
@app.get("/")
def root ():
    return {"welcome to pharmaflow"}