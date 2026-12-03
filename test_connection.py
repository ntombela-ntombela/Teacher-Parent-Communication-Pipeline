from app.db import get_connection
# Import the function from app/db.py.

try:
    # try = Try this code. If it fails, don't crash, go to 'except' instead.
    

    conn = get_connection()
    # Call function to open the connection.
    # If password is wrong, jump to except.

    cur = conn.cursor()
    # cur = Cursor -- lets you send SQL and get results.

    cur.execute("SELECT version();")
    # Send a SQL command: "What version of Postgres are you?"
    # Why? We use this because it works even if you have NO tables yet.
    

    row = cur.fetchone()
    # fetchone() = Get the first  row back from Postgres.

    print("CONNECTED TO POSTGRES!")
    print(row['version'])
    # Print the version.

    cur.close()
    # Close the cursor.

    conn.close()
    # Close the connection.

except Exception as e:
    # except = If ANY line in 'try' failed, come here instead of crashing.
    # e = The actual error message.

    print("FAILED TO CONNECT")
    print(e)
    # Print the error so i can debug