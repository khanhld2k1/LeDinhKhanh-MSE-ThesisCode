# main.py
from fastapi import FastAPI, BackgroundTasks
from pyngrok import ngrok
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from translate_message import translate_message, translate_message_with_censor
from censor import load_badwords, censor_text
from lang_detect import detect_language
from datetime import datetime
import firebase_admin
from firebase_admin import credentials, db
import uuid
import os

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
    firebase_admin.get_app()
except ValueError:
    cred = credentials.Certificate("gaming-chat-database-firebase-adminsdk-fbsvc-f8afea2657.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://gaming-chat-database-default-rtdb.firebaseio.com/'
    })

BADWORDS = load_badwords("bad_words/")

class Message(BaseModel):
    id: str
    user: str
    text: str
    time: str

@app.post("/chat")
async def handle_message(msg: Message, background_tasks: BackgroundTasks):

    msg_data = {
        "id": msg.id or str(uuid.uuid4()),
        "username": msg.user,
        "text": censor_text(msg.text, BADWORDS),
        "lang": detect_language(msg.text),
        "translated": False,
        "time": msg.time or datetime.now().strftime("%H:%M:%S")
    }

    db.reference("/messages").child(msg.id).set(msg_data)
    background_tasks.add_task(process_translation_and_update, msg.text, msg.id)

    return {"status": "message received"}

def process_translation_and_update(text, message_id):
    translated_text = translate_message(text)
    censor_translated = translate_message_with_censor(text)

    db.reference("messages").child(message_id).update({
        "translated": True,
        "translated_text": translated_text,
        "censor_translated": censor_translated,
    })

@app.get("/")
def root():
    return {"message": "Chat translation API is running."}



if __name__ == "__main__":
    # Start the tunnel before starting the app
    public_url = ngrok.connect(8000)
    print(f" * ngrok tunnel: {public_url}")

    # Run the FastAPI app
    uvicorn.run(app, host="127.0.0.1", port=8000)