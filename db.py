import psycopg2


def DB():
    conn=None
    # cursor=None
    try:
        conn = psycopg2.connect(
                dbname="dev_db",
                user="postgres",
                password="12345",
                host="localhost",
                port="5433"
            )
        print("Connection successful!")
        
        
    except psycopg2.DatabaseError as e:
            print(f"Database error: {e}") 
            return

    # try:
    #      cursor=conn.cursor()
    # except Exception as e:
    #      print(f"Error during cursor creation error: {e}")
    #      return

    return conn