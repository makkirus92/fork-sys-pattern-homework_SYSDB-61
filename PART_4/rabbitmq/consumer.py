
import pika

credentials = pika.PlainCredentials(
    'admin',
    'RabbitMQ_2026'
)

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='localhost',
        port=5673,
        credentials=credentials
    )
)

channel = connection.channel()

channel.queue_declare(queue='hello', durable=True)

def callback(ch, method, properties, body):
    print(f'[x] Received {body.decode()}')
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue='hello',
    on_message_callback=callback,
    auto_ack=False
)

print('[*] Waiting for messages. Press CTRL+C to exit')

channel.start_consuming()
