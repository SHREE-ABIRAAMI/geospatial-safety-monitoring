from flask import Flask, request, jsonify
from twilio.rest import Client
from flask_cors import CORS
from dotenv import load_dotenv
import os

app = Flask(__name__)
CORS(app)

load_dotenv()

account_sid = os.getenv('TWILIO_ACCOUNT_SID')
auth_token = os.getenv('TWILIO_AUTH_TOKEN')
twilio_number = os.getenv('TWILIO_NUMBER')

client = Client(account_sid, auth_token)

@app.route('/send-sms', methods=['POST'])
def send_sms():
    data = request.get_json()
    numbers = data.get('numbers', [])
    message_body = data.get('message', '')

    if not numbers or not message_body:
        return jsonify({"success": False, "error": "Missing numbers or message"}), 400

    for number in numbers:
        try:
            message = client.messages.create(
                from_=twilio_number,
                body=message_body,
                to=number
            )
            print(f"Message sent to {number}, SID: {message.sid}")
        except Exception as e:
            print(f"Failed to send to {number}, Error: {str(e)}")
            return jsonify({"success": False, "error": str(e)}), 500

    return jsonify({"success": True, "message": "Messages sent successfully"}), 200

if __name__ == '__main__':
    app.run(port=3000, debug=True)
