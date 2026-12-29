from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ValidationError, Field
from typing import Literal

app = FastAPI()

@app.get("/")
def home_page():
    return "Welcome to the home page"


class user_profile(BaseModel):
    name : str = Field(min_length=3,description="User Name with minimum of 3 characters")
    gender : Literal['Male','Female','Other']
    age : int | None = Field(default=18,ge=18,le=100) 

class profile_output(BaseModel):
    name: str
    gender: str


@app.post("/userprofile",response_model=profile_output)
def user_profile(data: user_profile):
    return {'name':data.name,
            'gender': data.gender,
             'age':data.age }


# @app.get("/user")
# def user_profile(user:str,gender=str,age=int):
#     if gender == "male":
#         return f"Hello, Mr. {user}, {age}"
#     else:
#         return f"Hello, Ms. {user}, {age}"


# @app.post("/user2")
# def user_profile(user:str,gender=str,age=int):
#     if gender == "male":
#         return f"Hello, Mr. {user}, {age}"
#     else:
#         return f"Hello, Ms. {user}"

employee_list ={100:'Admin',
                101:'HR',
                102:'Finance',
                103:'IT',
                104:'Ops'}

@app.get("/user_check")
def user_check(emp_id:int):

    if emp_id not in employee_list.keys():
        raise HTTPException(status_code=401,detail="Not a part of organization")
    return f"Hello emp: {emp_id}"


@app.get("/hr_access")
def hr_info(emp_id:int):
    if emp_id not in employee_list.keys():
        raise HTTPException(status_code=401,detail="Not a part of organization")

    if employee_list[emp_id] != 'HR':
        raise HTTPException(status_code=403,detail="You dont have access to this data")
    return f"Hello emp: {emp_id}, HR access provided" 




    
