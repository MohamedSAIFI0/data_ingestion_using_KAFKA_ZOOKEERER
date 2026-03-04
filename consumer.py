from kafka import KafkaConsumer
import json
import mysql.connector

consumer = KafkaConsumer(
    'products-topic',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    group_id='my-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

db = mysql.connector.connect(
    host="localhost",
    user="saifi",
    password="password",
    database="kafka_db"
)

cursor = db.cursor()

for message in consumer:
    data = message.value
    sql = "INSERT INTO products (name, price) VALUES (%s, %s)"
    cursor.execute(sql, (data["name"], data["price"]))
    db.commit()
    print("Inserted: ", data)
