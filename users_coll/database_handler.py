from db import DB

def userInsertDb(d):
    conn=DB()
    cur=None
    if conn is None:
        print("Cursor is empty")
        raise
    else:
        try:
            cur=conn.cursor()
        except Exception as e:
            print(f"Error during create cursor : {e}")
            raise

    try:
        cur.execute('insert into user_master (user_name,password,address1,age) values (%s,%s,%s,%s)',
                (d["user_name"],d["password"],d["address1"],d["age"]))
        
        conn.commit()
        # conn.close()
        return cur.rowcount
        
    
    except Exception as e:
        print(f"error during commit db : {e}")
        conn.rollback()
        # cur.close()
        raise

    finally: 
        conn.close()
   