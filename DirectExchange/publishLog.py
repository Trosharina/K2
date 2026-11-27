import sys
import pika

level = sys.argv[1]
text = ' '.join(sys.argv[2:]) or 'Zdravo'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.exchange_declare(exchange='logs', exchange_type='direct', durable=True)
channel.basic_publish(exchange='logs', routing_key=level, body=text)
print("Published: ",level, text)
conn.close()