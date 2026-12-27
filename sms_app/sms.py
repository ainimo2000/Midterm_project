import os
import requests
from dotenv import load_dotenv

load_dotenv()

def send_message(phone, message):
    key = os.getenv('TEXTBEE_API_KEY')
    if not key:
        return 'Failed', 'API key is missing.'
    try:
        r = requests.post(
            'https://api.textbee.dev/api/v1/gateway/send-sms',
            headers={'x-api-key': key},
            json={'recipients': [phone], 'message': message},
            timeout=10,
        )
    except requests.RequestException:
        return 'Failed', 'No response. Check your internet and phone before retrying.'
    if r.status_code == 401:
        return 'Failed', 'Wrong API key.'
    if not r.ok:
        return 'Failed', 'The provider rejected the message.'
    return 'Submitted', 'Message submitted. Delivery is not yet confirmed.'