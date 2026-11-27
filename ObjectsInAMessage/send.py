import sys
import pika

from message import Order

order = Order(article = sys.argv[1], amount = int(sys.argv[2]))

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue = 'hello', durable=True)
channel.basic_publish(exchange='', routing_key='hello', body = order.model_dump_json())
print("Sent", order)
conn.close()