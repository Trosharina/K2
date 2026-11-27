import sys
import pika

queue_name = sys.argv[1]
text = ' '.join(sys.argv[2:])

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.confirm_delivery()
try:
    channel.basic_publish(exchange='', routing_key=queue_name, body = text, mandatory=True)
    print("Server confirmed: ", text)
except pika.exceptions.UnroutableError:
    print("No queue has confirmed the message")
conn.close()