import pymysql

def test_db_connection():
    connection = pymysql.connect(
        host='localhost',
        user='app',
        password='pass',
        database='app',
        charset='utf8mb4'
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            assert result[0] == 1
        print("✅ Подключение к БД работает!")
    finally:
        connection.close()
