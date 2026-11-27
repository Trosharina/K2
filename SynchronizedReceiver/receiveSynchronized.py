import pika

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue='hello', durable=True)

for method, properies, body in channel.consume(queue='hello', inactivity_timeout=10):
    if method is None:
        print("No message received in 10 minutes, session terminated.")
        break
    print("Received: ", body.decode())
    channel.basic_ack(method.delivery_tag)

channel.cancel()
conn.close()