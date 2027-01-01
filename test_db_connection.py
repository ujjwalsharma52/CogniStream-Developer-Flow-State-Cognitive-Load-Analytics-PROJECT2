from src.ingestion.database import get_db_connection


def test_database_connection():
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT version();")
                result = cursor.fetchone()

                print("PostgreSQL Connection Successful!")
                print("Database:", connection.info.dbname)
                print("PostgreSQL Version:", result[0])

    except Exception as error:
        print("Database Connection Failed!")
        print("Error:", error)


if __name__ == "__main__":
    test_database_connection()