from fastapi import FastAPI , Depends , File , UploadFile
from pydantic import BaseModel , Field
from typing import List

app = FastAPI()

class User(BaseModel):
    name: str
    email: str
    age: int = None   
@app.get("/users/{id}")
def get_user(id: int):
    return {"id": id, "name": "Ansh"}

@app.post("/users/")
def create_user(user: User): 
    return {"message": "User created"}

@app.put("/users/{id}")
def update_full_user(id: int, user: User):
    # poori user object replace ho jayegi
    return {"message": "User fully updated"}

@app.patch("/users/{id}")
def update_partial(id: int, email: str):
    # sirf email update hoga, baaki fields same rahenge
    return {"message": "Email updated"}

@app.delete("/users/{id}")
def delete_user(id: int):
    return {"message": f"User {id} deleted"}
