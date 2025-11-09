import tkinter as tk
import gtts
import os

window = tk.Tk()
window.title('Text to Speech Converter')
window.geometry('800x800')

def convertTextToSpeech():
    entry = textbox.get('1.0', 'end-1c')
    print(entry)
    submitBtn.config(state = 'disabled', cursor = 'hand2')

    if entry:
        audio = gtts.gTTS(entry, lang = 'te')
        audio.save('Audio.mp3')
        os.system('Audio.mp3')

    submitBtn.config(state = 'normal', cursor = 'hand2')


heading = tk.Label(window, text='Text to Speech Converter', font=('Verdana', 30), fg='#03045e', bg='#90e0ef', width=200, height=2)
heading.pack()

textbox = tk.Text(window, font=('Verdana', 20), width = 40, height = 10, cursor = 'hand2')
textbox.pack(pady = 20)

submitBtn = tk.Button(window, font=('Verdana', 30), text = 'Submit', command = convertTextToSpeech)
submitBtn.pack(pady = 20)

window.mainloop()