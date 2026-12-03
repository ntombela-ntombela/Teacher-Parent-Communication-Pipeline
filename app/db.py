
# Operating System library = read environment variables
import os


import psycopg
# psycopg = lets Python talk to Postgres.

from psycopg.rows import dict_row
# dict_row = tells psycopg to return each record as a dictionary


from dotenv import load_dotenv
# load_dotenv = Function that reads  .env file and loads it into memory


load_dotenv()
# Run the loader.


def get_connection():
    # Need to talk to the DB, call this function.
    # It returns an open connection object.

    return psycopg.connect(
        # psycopg.connect() = Open a new connection to Postgres.
        # It needs 5 pieces of info, all from .env:

        host=os.getenv("DB_HOST", "localhost"),
        # os.getenv("DB_HOST", "localhost") =
        # Look for DB_HOST in .env.  use 'localhost' as a fallback.
    

        port=os.getenv("DB_PORT", "5432"),
        # Look for DB_PORT in .env, fallback to "5432".

        dbname=os.getenv("DB_NAME", "mvaba_high_school"),
        # dbname = Which database to open. Fallback to "mvaba_high_school".

        user=os.getenv("DB_USER", "wt_ntombela"),
        # user = Which Postgres user to log in as.

        password=os.getenv("DB_PASSWORD"),
        # password = The secret, find in .env
    

        row_factory=dict_row,
        # row_factory = Format results as dictionary.
    )

def get_db():
    # FastAPI calls this function to gets a connection, uses it, then close it.

    conn = get_connection()
    # Open a connection.

    try:

       with conn.cursor() as cur:
           yield cur
        # yield = Pause here and HAND the connection to FastAPI route.
    

    finally:
        # finally = Always runs, even if the code above crashes.

        conn.close()
        # Close the connection.