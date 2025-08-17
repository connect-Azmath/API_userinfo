from fastapi import FastApi
from pydantic import BaseModel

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
        return {"message": "User data updated successfully", "user":user_data[user_id]}
    else:
        return {"message": "User does not exists"}
                
