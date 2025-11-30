from flask import Flask
import redis

app = Flask(__name__)

# Connect to Redis (host = service name in docker-compose)
r = redis.Redis(host='redis', port=6379, decode_responses=True)

@app.route('/')
def home():
    r.incr('counter')
    count = r.get('counter')
    return f"Hello from Flask! Visitors Count: {count}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
