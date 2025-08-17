from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/add")
def add(a:int,b:int):
    return a+b
# http://127.0.0.1:8000/docs      FastApi ui
# http://127.0.0.1:8000/?a=5&b=2
print(add(3,4))

class subtractmodel(BaseModel):
    a:int
    b:int

# @app.post("/sub")
def subtract(a:int, b:int):
    return a-b

@app.post("/sub")
def sub_num(model : subtractmodel):
    return subtract(model.a, model.b)

# print(subtract(a,b))
  
user_data = {
    1: {"name":"Az", "age":30},
    2: {"name":"Ak", "age":20},
    3: {"name":"Sd", "age":16}
}

class User(BaseModel):
    name:str
    age:int

@app.put("/user_data/data/update/{user_id}")
def user_update(user_id:int, user:User):
    if user_id in user_data:
        user_data[user_id]=user.dict
        print(user_data)
        return {"message": "User data updated successfully", "user":user_data[user_id]} 
    else:
        return {"message": "User does not exists"}
                

@app.delete("/user_data/data/delete/{user_id}")
def user_delete(user_id:int):
    if user_id in user_data:
        del user_data[user_id]
        print(user_data)
        return {"message": "User data deleted", "user":user_data[user_id]} 
    else:
        return {"message": "User does not exists"}
    