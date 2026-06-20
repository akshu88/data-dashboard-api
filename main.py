from fastapi import FastAPI, UploadFile, File, HTTPException
from analyzer import analyze_csv
import io, base64
import pandas as pd
 

app = FastAPI()

@app.post("/analyze")
async def upload_data(file:UploadFile = File(...)):
    contents = await file.read()
    try:
        data = pd.read_csv(io.BytesIO(contents))
    except :
        # print("ERROR")
        raise HTTPException(status_code=400, detail="Invalid File. Please select the right file!")
    results = analyze_csv(data)
    return results

@app.get("/health")
def health_check():
    return{"status": "ok"}