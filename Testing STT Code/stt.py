from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
import speech_recognition as sr

screen = Tk()

screen.config(background = "red")
screen.geometry("700x700")
screen.title("Listboxes")

def translate():
    object = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("Start to Speak")
        myAudio = object.listen(source)
        try:
            data = object.recognize_google(myAudio) 
        except:
            data = "Sorry! Could not recognize your audio!"    
        Label(screen, text=data).place(x = 50, y=50)    
    
translateButton = Button(screen, text="Speak", command = translate).place(x = 300, y= 300)

screen.mainloop()