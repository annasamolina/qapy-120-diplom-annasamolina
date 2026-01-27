import pymysql
            
def get_db_connection():
    return pymysql.connect(
        host='localhost', 
        user='app',
        password='pass',
        database='app',
        charset='utf8mb4'
    )
            
def test_payment_record_exists():
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM payment_entity WHERE status = 'APPROVED'")
            count = cursor.fetchone()[0]
            assert count > 0, "Нет записей об успешной оплате"
    finally:
        connection.close()

def test_credit_record_exists():
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM credit_request_entity WHERE status = 'APPROVED'")
            count = cursor.fetchone()[0]
            assert count > 0, "Нет записей об успешном кредите"
    finally:
        connection.close()
