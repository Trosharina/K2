import sys
import pika

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
for quantity in sys.argv[1:]:
    channel.basic_publish(exchange='', routing_key='orders', body = quantity)
    print("Order sent: ", quantity)
conn.close()