from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/api/user")
def root():
    return [
        {"nombre": "Braian"},
        {"nombre": "Juan"},
        {"nombre": "Maria"}
    ]

@app.get("/api/user/{user_id}")
def root(user_id: int):
    return {"nombre": f"Juan {user_id}"}