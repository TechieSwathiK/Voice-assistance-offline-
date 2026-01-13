import queue, pyttsx3, json, datetime
import sounddevice as sd
from vosk import Model, KaldiRecognizer

model = Model('model')
recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
tts_engine = pyttsx3.init()

def callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))

def process_query(query):
    query = query.lower()
    if 'time' in query:
        now = datetime.datetime.now().strftime('%H:%M')
        response = f"The current time is {now}."
    elif "date" in query:
        now = datetime.datetime.now().strftime('%B %d, %Y')
        response = f"Today's date is {now}."
    else:
        response = "Sorry. I didn't understand that."
with sd.RawInputStream(s)
