from fastapi import FastAPI
app = FastAPI()
containers = [{"id": 1, "number": "TEST1234567", "idle_days": 12}, {"id": 2, "number": "TEST7654321", "idle_days": 3}]
@app.get("/containers")
def list_containers(): return containers