import sys
import pika
from message import Order

name = sys.argv[1] if len(sys.argv) > 1 else 'receiver'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue = 'hello', durable=True)

def on_message(ch, method, properties, body):
    order = Order.model_validate_json(body)
    print(name, 'received: ', order.article, order.amount)

channel.basic_consume(queue='hello', on_message_callback=on_message, auto_ack=True)
print("Awaiting messages... (CTRL + C to exit)")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()