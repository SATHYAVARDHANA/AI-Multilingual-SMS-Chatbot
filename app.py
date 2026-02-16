from flask import Flask, request
from chatbot.model import generate_response
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/")
def home():
    return "Chatbot server running 🚀"

# 🔥 THIS IS WHAT YOU WERE MISSING
@app.route("/sms", methods=["POST"])
def sms_reply():
    incoming_msg = request.form.get("Body")
    print("Incoming message:", incoming_msg)

    ai_response = generate_response(incoming_msg)
    print("AI response:", ai_response)

    resp = MessagingResponse()
    resp.message(ai_response)

    return str(resp)

@app.route("/test")
def test():
    response = generate_response("Hello, how are you?")
    return response if response else "EMPTY RESPONSE"

if __name__ == "__main__":
    app.run(debug=True)
