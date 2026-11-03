import pika

HOST, PORT = 'localhost', 5672
USER, PASSWORD = 'guest', 'guest'

conn = pika.BlockingConnection(
    pika.ConnectionParameters(HOST, PORT,
                              credentials = pika.PlainCredentials(USER, PASSWORD))
)

channel = conn.channel()

channel.queue_declare(queue = 'hello', durable = True)
def on_message(ch, method, properties, body):
    print("Recieved: ", body.decode())

channel.basic_consume(queue = 'hello', on_message_callback = on_message, auto_ack = True)
channel.start_consuming()

conn.close()