import sys
import pika

name = sys.argv[1]
templates = sys.argv[2:]

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.exchange_declare(exchange='sport', exchange_type='topic', durable=True)
queue_name = channel.queue_declare(queue='', exclusive=True).method.queue
for level in templates:
    channel.queue_bind(queue=queue_name,exchange='sport', routing_key=level)

print("My queue: ", queue_name)

def on_message(ch, method, properties, body):
    print(name, " received: ", method.routing_key, body.decode())

channel.basic_consume(queue=queue_name, on_message_callback=on_message, auto_ack=True)
print("Awaiting messages... (CTRL + C to exit)")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()