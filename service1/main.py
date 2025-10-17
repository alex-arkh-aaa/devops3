from fastapi import FastAPI
import datetime
import uvicorn

app = FastAPI(title="Microservice 1")

@app.get("/")
def read_root():
    return {"message": "Hello from Service 1"}

@app.get("/data")
def get_data():
    return {
        "service": "Service 1", 
        "timestamp": datetime.datetime.now().isoformat(),
        "data": "Data from service 1"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)