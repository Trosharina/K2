import sys
import pika

tekst = ' '.join(sys.argv[1:]) or 'Zdravo'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue = 'hello', durable = True)
channel.basic_publish(exchange='', routing_key='hello', body=tekst)
print("Sent: ", tekst)
conn.close()