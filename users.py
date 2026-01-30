from db import DB 
import json

def AddUser(name,pwd,age,address1):
    # userData="""
    #         {"user_name":"User1",
    #         "age":18,
    #         "address1":"Address coimbatore",
    #         "password":"1234567"
    #         }
    #         """

    # d=json.loads(userData)

    if name==None or name=="" or age < 18 or len(pwd)<7:
        print("invalid input")
        return True,"Invalid input",None

    
    conn=DB()
    cur=None
    if conn is None:
        print("Cursor is empty")
        return True,"Internal server error",None
    else:
        try:
            cur=conn.cursor()
        except Exception as e:
            print(f"Error during create cursor : {e}")
            return True,"Internal server error",None

    try:
        cur.execute('insert into user_master (user_name,password,address1,age) values (%s,%s,%s,%s)',
                (name,pwd,address1,age))
        
    
    except Exception as e:
        print(f"error during execute : {e}")
        # cur.close()
        return True,"Internal server error",None
    

    try:
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"error during commit db : {e}")
        # cur.close()
        return True,"Internal server error",None
    
    print("User inserted successfully")
    return False,"User added successfully",None

def UserGetById(userId):
  


    conn=DB()
    cur=None
    if conn is None:
        print("Cursor is empty")
        return True,"Internal server error",None
    else:
        try:
            cur=conn.cursor()
        except Exception as e:
            print(f"Error during create cursor : {e}")
            return True,"Internal server error",None

    try:
        cur.execute('select user_name,age,address1 from user_master where user_id = %s',
                (userId,))
        
    
    except Exception as e:
        print(f"error during execute : {e}")
        # cur.close()
        return True,"Internal server error",None
    
    data=cur.fetchone()
    # print(data)
    # print("User inserted successfully")

    userData={
        'UserName' : data[0],
        'Age' : data[1],
        'Address1' : data[2],
    }

    print("user get by id json data structure  : ",userData)

    return False,"Data returned successfully",userData
    
def UserGetAll(start,limit):
  
    conn=DB()
    cur=None
    if conn is None:
        print("Cursor is empty")
        return True,"Internal server error",None
    else:
        try:
            cur=conn.cursor()
        except Exception as e:
            print(f"Error during create cursor : {e}")
            return True,"Internal server error",None

    try:
        cur.execute('select user_name,age,address1 from user_master limit %s offset %s',(limit,start-1))
        
    
    except Exception as e:
        print(f"error during execute : {e}")
        # cur.close()
        return True,"Internal server error",None
    
    data=cur.fetchall()
    # print(data)
    # print("User inserted successfully")

    dataColl=[]

    for eData in data:
       dataColl.append({'UserName':eData[0],  'Age' : eData[1], 'Address1' : eData[2],})

 
    # print("user collection data  : ",dataColl)
    return False,"Data returned succesffuly",dataColl
    

def UserUpdate(userId,name,age,address1):
  
    conn=DB()
    cur=None
    if conn is None:
        print("Cursor is empty")
        return True,"Internal server error",None
    else:
        try:
            cur=conn.cursor()
        except Exception as e:
            print(f"Error during create cursor : {e}")
            return True,"Internal server error",None
        
    if name==None or name=="" or age < 18 :
        print("invalid input")
        return True,"Invalid input",None
    try:
        cur.execute('update user_master set user_name = %s, age = %s, address1 = %s where user_id = %s',
                    (name,age, address1,userId))
        
    
    except Exception as e:
        print(f"error during execute : {e}")
        # cur.close()
        return  True,"Internal server error",None
    
    try:
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"error during commit db : {e}")
        # cur.close()
        return True,"Internal server error",None
    
    # print("User updated successfully")
    return False,"User updated successfully",None


def UserDelete(userId):
  
    conn=DB()
    cur=None
    if conn is None:
        print("Cursor is empty")
        return True,"Internal server error",None
    else:
        try:
            cur=conn.cursor()
        except Exception as e:
            print(f"Error during create cursor : {e}")
            return True,"Internal server error",None
        
    print(userId)
    try:
        cur.execute('delete from user_master where user_id = %s',
                    (userId,))
        
    
    except Exception as e:
        print(f"error during execute : {e}")
        # cur.close()
        return  True,"Internal server error",None
    
    try:
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"error during commit db : {e}")
        # cur.close()
        return True,"Internal server error",None
    
    # print("User updated successfully")
    return False,"User deleted successfully",None