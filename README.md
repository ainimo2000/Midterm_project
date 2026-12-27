# SMS Sender App

## Objectives
A web app that lets a user send SMS from a browser. It is for users who want a simple way to type and send a text.

## Member and Tasks
AiNi: setup, form, validation, SMS integration, testing, documentation, video

## Features
- SMS form
- Input validation
- Success and error messages
- Message history

## Workflow
Open app, type number and message, validate, send to textbee, phone sends SMS, show result and save history.

## Project Structure
- sms_project: settings and main URL
- sms_app: form, views, model, template, SMS code

## Technologies
Python, Django, HTML, requests, python-dotenv, textbee

## Installation
1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. python manage.py migrate

## SMS Provider Setup
1. Create a textbee account.
2. Install the textbee app on an Android phone, allow SMS, and link it.
3. Copy .env.example to .env and put your API key.

## Run
python manage.py runserver
Open http://127.0.0.1:8000

## Security
The API key is in .env, which is not uploaded. The form has CSRF protection.

## Testing Results
| Test | Expected | Result |
|---|---|---|
| Empty inputs | Error shown | Passed |
| 09 number format | Error shown | Passed |
| Valid input | Submitted and received | Passed |
| Phone has no load | textbee shows Failed | Passed |
| Wrong API key | Error shown | Passed |
| Missing API key | Error shown | Passed |
| No internet | Error shown | Passed |

## Screenshots
![Form](screenshots/form.png)
![Errors](screenshots/errors.png)
![Success](screenshots/success.png)
![History](screenshots/history.png)
![Received SMS](screenshots/received.png)
![textbee status](screenshots/textbee.png)

## Known Limitations
- Needs an Android phone with internet and SMS load.
- "Submitted" does not mean delivered. The app does not check delivery.
- Accepts only +639 numbers.
