import json
from .database_handler import userInsertDb
def userInsertHandler(userData):

    d=json.loads(userData)

    if d["user_name"]==None or d["user_name"]=="" or d["age"] < 18 or len(d["password"])<7:
        print("invalid input")

    try:
     returnData=userInsertDb(d)
    except:
       return {"error":"Database error"}
    
    return {
       "message":"User Inserted successfully",
       "return_data":returnData
    }