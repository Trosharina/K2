import sys
import pika

color = sys.argv[1]
text = ' '.join(sys.argv[2:]) or 'Zdravo'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.exchange_declare(exchange='colors', exchange_type='headers', durable=True)
channel.basic_publish(exchange='colors', routing_key=color, body=text,
                      properties=pika.BasicProperties(headers={'boja': color}))
print("Published:", color, text)
conn.close()