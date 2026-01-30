from fastapi import FastAPI
from users import UserGetById as user_get_by_id_service
from users import UserGetAll as userGetAllService
from users import AddUser as userAddService
from users import UserUpdate as userUpdateService
from users import UserDelete as userDeleteService
from pydantic import BaseModel


app = FastAPI()

@app.get("/get/user-detail")
def get_user(user_id: int):
    errorFlag, message, data = user_get_by_id_service(user_id)

    if errorFlag:
        return {"error_flag": True, "message": message}

    return {
        "error_flag": False,
        "message": message,
        "data": data
    }

class UserGetAllStruct(BaseModel) :
    start : int | None = 1
    limit : int | None = 5

@app.post("/getAll/user-detail")
def get_user(InpData : UserGetAllStruct):
    errorFlag, message, data = userGetAllService(InpData.start,InpData.limit)

    if errorFlag:
        return {"error_flag": True, "message": message}

    return {
        "error_flag": False,
        "message": message,
        "data": data
    }



class UserAddStruct(BaseModel) :
    name : str | None = ""
    age : int | None = 0
    address1 : str | None = ""
    pwd : str | None = ""

@app.post("/user/add")
def get_user(InpData : UserAddStruct):
    errorFlag, message, data = userAddService(InpData.name,InpData.pwd,InpData.age,InpData.address1)

    if errorFlag:
        return {"error_flag": True, "message": message}

    return {
        "error_flag": False,
        "message": message,
        "data": data
    }



class UserUpdateStruct(BaseModel) :
    user_id : int
    name : str | None = ""
    age : int | None = 0
    address1 : str | None = ""
   

@app.post("/user/update")
def get_user(InpData : UserUpdateStruct):
    errorFlag, message, data = userUpdateService(InpData.user_id,InpData.name,InpData.age,InpData.address1)

    if errorFlag:
        return {"error_flag": True, "message": message}

    return {
        "error_flag": False,
        "message": message,
        "data": data
    }


@app.delete("/user/delete")
def get_user(user_id : int):
    errorFlag, message, data = userDeleteService(user_id)

    if errorFlag:
        return {"error_flag": True, "message": message}

    return {
        "error_flag": False,
        "message": message,
        "data": data
    }

