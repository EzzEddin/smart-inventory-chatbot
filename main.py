# Standard imports
import os
import uuid

# Third-party imports
from dotenv import load_dotenv
from twilio.rest import Client
from flask import Flask, jsonify, request
from langchain.schema import HumanMessage
from langchain_core.messages import AIMessage

# Local imports
from models import Product, session
from agent import inventory_agent

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
client = Client(account_sid, auth_token)

app = Flask(__name__)

@app.route('/')
def hello_world():
    return jsonify({
        'status': 'success',
        'message': 'Welcome to Smart Inventory Chatbot API'
    })

def send_message(body_text):
    client.messages.create(
        from_=f"whatsapp:{os.getenv('TWILIO_PHONE_NUMBER')}",
        body=body_text,
        to=f"whatsapp:{os.getenv('MY_PHONE_NUMBER')}"
    )

@app.route("/message", methods=["POST"])
def reply():
    print("Sending a WA message...")
    # Get the message body from the request
    body = request.form.get("Body", "")
    user_phone_number = request.form.get("From", "")
    
    # Use a unique session ID for each user, e.g., their phone number
    session_id = user_phone_number 

    message = body.lower()
    
    try:
        initial_state = {
            "messages": [HumanMessage(content=message)],
            "session_id": session_id,
        }
        # Process the message with the LangGraph agent
        agent_response = inventory_agent.invoke(
            initial_state,
            config={"configurable": {"thread_id": session_id}}
        )
        print("Agent response:", agent_response)

        # Extract the last AIMessage content from the response
        for msg in reversed(agent_response.get("messages", [])):
            if isinstance(msg, AIMessage) and msg.content:
                response_message = msg.content
                break # Found the last AI message, exit loop
            
        # Send WhatsApp message with the agent's response
        send_message(response_message)
        return jsonify({"status": "success", "message": response_message})
    except Exception as e:
        error_message = f"Sorry, I encountered an error"
        send_message(error_message)
        print(f"Error: {e}")
        return jsonify({"status": "error", "message": error_message})


if __name__ == '__main__':
    app.run(debug=True, port=8000)
