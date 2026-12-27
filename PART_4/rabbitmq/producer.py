
import pika

credentials = pika.PlainCredentials(
    'admin',
    'RabbitMQ_2026'
)

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='localhost',
        port=5672,
        credentials=credentials
    )
)

channel = connection.channel()

channel.queue_declare(queue='hello', durable=True)

message = 'Hello RabbitMQ!'

channel.basic_publish(
    exchange='',
    routing_key='hello',
    body=message,
    properties=pika.BasicProperties(
        delivery_mode=2
    )
)

print(f'[x] Sent {message}')

connection.close()
