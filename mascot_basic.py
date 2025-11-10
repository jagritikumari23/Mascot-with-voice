import sys
import os
import requests
import datetime
import wikipedia
import webbrowser
import smtplib
import pyttsx3
import speech_recognition as sr
from PyQt5.QtWidgets import QApplication, QLabel, QMenu
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation
from PyQt5.QtGui import QMovie, QFont
import psutil
import random
import time

# ------------------- Voice Engine -------------------
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am Max, your desktop mascot assistant!")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 2
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-GB')
        print(f"User said: {query}")
    except Exception:
        print("Say that again please...")
        return "None"
    return query.lower()

def sendEmail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login('youremail@gmail.com','your-password')
        server.sendmail('youremail@gmail.com', to, content)
        server.quit()
        speak("Email has been sent successfully.")
    except:
        speak("Sorry, I am unable to send the email.")

# ------------------- Speech Bubble -------------------
class SpeechBubble(QLabel):
    def __init__(self, parent, text, duration=2000):
        super().__init__(parent)
        self.setText(text)
        self.setStyleSheet("""
            QLabel {
                background-color: white;
                border: 2px solid black;
                border-radius: 10px;
                padding: 5px;
            }
        """)
        self.setFont(QFont("Arial", 10))
        self.adjustSize()
        self.move(0, -self.height() - 10)
        self.anim = QPropertyAnimation(self, b"windowOpacity")
        self.anim.setDuration(duration)
        self.anim.setStartValue(1)
        self.anim.setEndValue(0)
        self.anim.finished.connect(self.deleteLater)
        self.anim.start()

# ------------------- Mascot -------------------
class Mascot(QLabel):
    def __init__(self, idle_gif, talking_gif):
        super().__init__()
        self.idle_gif = idle_gif
        self.talking_gif = talking_gif

        # Load idle GIF
        self.movie = QMovie(self.idle_gif)
        self.setMovie(self.movie)
        self.movie.start()
        self.adjustSize()

        # Frameless, transparent, always on top
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Movement
        self.vx = 2
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.move_step)
        self.timer.start(30)

        # Idle behavior timer
        self.idle_timer = QTimer(self)
        self.idle_timer.timeout.connect(self.random_idle_behavior)
        self.idle_timer.start(5000)  # every 5 seconds

        # Dragging
        self.drag_position = None

    def move_step(self):
        x = self.x() + self.vx
        y = self.y()
        screen = QApplication.primaryScreen().availableGeometry()
        if x < 0 or x + self.width() > screen.width():
            self.vx *= -1
        self.move(x, y)

    # Random idle animations and phrases
    def random_idle_behavior(self):
        # Slight vertical movement
        self.move(self.x(), self.y() + random.choice([-5, 0, 5]))
        # Blink effect: small pause and adjust size
        if random.random() < 0.3:
            self.movie.setFileName(self.talking_gif)
            self.movie.start()
            QTimer.singleShot(700, self.set_idle_gif)  # back to idle

        # Random phrase
        if random.random() < 0.2:
            phrases = ["I'm here if you need me!", "👋 Hello there!", "Ready to assist!", "Just chilling..."]
            bubble = SpeechBubble(self, random.choice(phrases))
            bubble.show()
            speak(bubble.text())

    def set_idle_gif(self):
        self.movie.setFileName(self.idle_gif)
        self.movie.start()

    # Mouse events
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
            self.speak_and_listen()
        elif event.button() == Qt.RightButton:
            self.open_context_menu(event)

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self.drag_position:
            self.move(event.globalPos() - self.drag_position)
            event.accept()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = None

    def open_context_menu(self, event):
        menu = QMenu(self)
        exit_action = menu.addAction("Exit Mascot")
        action = menu.exec_(event.globalPos())
        if action == exit_action:
            QApplication.quit()

    # Interaction: speak then listen
    def speak_and_listen(self):
        greetings = ["Hi 👋 I'm Max!", "Hello! Ready for your command?", "Hey there!"]
        message = random.choice(greetings)
        bubble = SpeechBubble(self, message, duration=2500)
        bubble.show()

        # Talking GIF while speaking
        self.movie.setFileName(self.talking_gif)
        self.movie.start()
        speak(message)
        time.sleep(0.5)

        # Thinking bubble while listening
        thinking_bubble = SpeechBubble(self, "...")
        thinking_bubble.show()
        query = takeCommand()
        thinking_bubble.deleteLater()

        # Back to idle
        self.set_idle_gif()
        self.handleCommand(query)

    # Command handling
    def handleCommand(self, query):
        if not query or query == "none":
            speak("I didn't catch that.")
            return
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)
        elif 'open youtube' in query:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")
        elif 'open google' in query:
            webbrowser.open("https://google.com")
            speak("Opening Google")
        elif 'open stackoverflow' in query:
            webbrowser.open("https://stackoverflow.com")
            speak("Opening StackOverflow")
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")
        elif 'email to jagriti' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "jk0823506@gmail.com"
                sendEmail(to, content)
            except:
                speak("Sorry, I cannot send the email now.")
        elif 'battery' in query:
            battery = psutil.sensors_battery()
            if battery:
                speak(f"The system has {battery.percent} percent battery remaining.")
        else:
            speak("Sorry, I don't know that command.")

# ------------------- Main -------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    wishMe()

    # GIFs
    idle_gif = "mascot_idle.gif"
    talking_gif = "mascot_talking.gif"

    # Download GIFs if not exist
    if not os.path.exists(idle_gif):
        r = requests.get("https://media.giphy.com/media/aSSUI8IAVH5vHWjOw7/giphy.gif")
        with open(idle_gif, 'wb') as f: f.write(r.content)
    if not os.path.exists(talking_gif):
        r = requests.get("https://media.giphy.com/media/3o7TKCj7C8tOAd4XY0/giphy.gif")
        with open(talking_gif, 'wb') as f: f.write(r.content)

    mascot = Mascot(idle_gif, talking_gif)
    screen = app.primaryScreen().availableGeometry()
    mascot.move(50, screen.height() - 200)
    mascot.show()

    sys.exit(app.exec_())








