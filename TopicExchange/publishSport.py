import sys
import pika

key = sys.argv[1]
text = ' '.join(sys.argv[2:]) or 'Zdravo'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.exchange_declare(exchange='sport', exchange_type='topic', durable=True)
channel.basic_publish(exchange='sport', routing_key=key, body=text)
print("Published: ",key, text)
conn.close()