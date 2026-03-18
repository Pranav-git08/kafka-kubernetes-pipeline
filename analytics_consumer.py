import pandas as pd
from confluent_kafka.avro import AvroConsumer

# Configuration for K8s Tunnels
config = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'k8s-analytics-group',
    'schema.registry.url': 'http://localhost:8081',
    'auto.offset.reset': 'earliest'
}

consumer = AvroConsumer(config)
consumer.subscribe(['sensor_data_v3'])

data_log = []

print("📊 [K8s Analytics] Reading stream and calculating averages...")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None: continue
        
        data_log.append(msg.value())
        
        # Pandas Real-Time Analysis
        df = pd.DataFrame(data_log)
        if not df.empty:
            avg_temp = df['temperature'].mean()
            max_temp = df['temperature'].max()
            print(f"📈 Records: {len(df)} | Avg: {avg_temp:.2f}°C | Max: {max_temp:.2f}°C")

except KeyboardInterrupt:
    print("Consumer stopped.")
finally:
    consumer.close()