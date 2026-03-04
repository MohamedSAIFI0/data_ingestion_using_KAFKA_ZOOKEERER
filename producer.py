from kafka import KafkaProducer
import json

producer= KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

with open("data.txt", "r") as file:
    for line in file:
        name, price = line.strip().split(",")
        data = {
            "name": name,
            "price": float(price)
        }
        producer.send("products-topic", data)

producer.flush()
print("Data sent to kafka")

