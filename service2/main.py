from fastapi import FastAPI
import requests
import datetime
import uvicorn

app = FastAPI(title="Microservice 2")

@app.get("/")
def read_root():
    return {"message": "Hello from Service 2"}

@app.get("/data")
def get_data():
    # Дергаем API первого сервиса
    try:
        response = requests.get("http://service1:8000/data")
        service1_data = response.json()
    except Exception as e:
        service1_data = {"error": f"Service 1 unavailable: {str(e)}"}
            
    return {
        "service": "Service 2",
        "timestamp": datetime.datetime.now().isoformat(), 
        "data": "Data from service 2",
        "service1_data": service1_data
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)