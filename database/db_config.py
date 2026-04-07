import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="likitha@1423",
        database="cyber_sentinel"
    )