import sys
import pika

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue="works", durable=True)
for work in sys.argv[1:]:
    channel.basic_publish(exchange='', routing_key="works",body = work)
    print("Work sent: ", work)

conn.close()