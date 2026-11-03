import pika

HOST, PORT = 'localhost', 5672
USER, PASSWORD = 'guest', 'guest'

conn = pika.BlockingConnection(
    pika.ConnectionParameters(HOST, PORT,
                              credentials = pika.PlainCredentials(USER, PASSWORD))
)

channel = conn.channel()

channel.queue_declare(queue = 'hello', durable = True)
channel.basic_publish(exchange = '',
                      routing_key = 'hello',
                      body = 'Hello World!')

print("Sent")

conn.close()