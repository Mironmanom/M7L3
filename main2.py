import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import time
import random

dif = ""

health = 3 

score = 0 

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

while True:
    
    ch = int(input("Выберите сложность от одного до трёх."))
    
    if ch == 1:
        dif = "easy"
    elif ch == 2:
        dif = "medium"
    else:
        dif = "hard"




    word = random.choice(words_by_level[dif])

    time.sleep(0.5)

    print(f"Ваше слово : {word} переводите его на английский.")

    duration = 5  # секунды записи
    sample_rate = 44100
    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        print("Ты сказал...", text.lower())
        text = text.lower()
        translator = Translator()
        translated = translator.translate(word.lower(), dest="en")  # здесь 'en' — это английский
        if translated.text.lower() == text :
            print("Правильно! \U0001F600")
            score += 1
            print("Твои очки:",score)
        else:
            print("Ты ошибся ")
            health -= 1
            print('Твои жизни',health)
            if health <= 0:
                score = 0
                health = 3 
                print("Ты проиграл.")
                time.sleep(1)
    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")

  

