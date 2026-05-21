from flask import Flask, request

# Create a web server application
app = Flask(__name__)

# Create a route that listens for POST requests at the specified URL
@app.route('/api/tamper-alert', methods=['POST'])
def handle_tamper_alert():
    # Get the JSON data sent by the ESP32
    data = request.get_json()
    
    # Print a clear message to the terminal
    print("----------------------------------------")
    print(f"🚨 ALERT: Tamper Detected! 🚨")
    print(f"   Device ID: {data.get('deviceId')}")
    print(f"   Event: {data.get('event')}")
    print("----------------------------------------")
    
    # Send a success response back to the ESP32
    return {"status": "success", "message": "Alert received"}, 200

# Start the server
if __name__ == '__main__':
    # '0.0.0.0' makes the server accessible from other devices on your network
    app.run(host='0.0.0.0', port=5000, debug=True)
