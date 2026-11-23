import sys

import pika

text = ' '.join(sys.argv[1:]) or 'Zdravo!'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()

channel.exchange_declare(exchange='announcements', exchange_type='fanout', durable = True)
channel.basic_publish(exchange='announcements', routing_key='', body=text)
print("Published:", text)
conn.close()
