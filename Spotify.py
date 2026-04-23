from tkinter import*
from tkinter import filedialog
import pygame
pygame.init()
import os

screen = Tk()
screen.geometry("300x500")
screen.title("Spotify")
screen.config(background = 'gray13')
playlist = []
index = 0
paused = False

def load_songs():
    global playlist, index
    file = filedialog.askopenfilenames(filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")])
    #print(file)
    if file:
        playlist = list(file)
        title1.config(text = os.path.basename(playlist[index]))
        play_song()

def play_song():
    global playlist, index, paused
    if paused == True:
        pygame.mixer.music.unpause()
        paused = False
    else:
        pygame.mixer.music.load(playlist[index])
        pygame.mixer.music.play()
        title1.config(text = os.path.basename(playlist[index]))

def pause_song():
    global playlist, index, paused
    pygame.mixer.music.pause()
    paused = True

def stop_song():
    pygame.mixer.music.stop()

def prev_song():
    global playlist, index
    if index >= 1:
        index -= 1
        play_song()

def next_song():
    global playlist, index
    if index < len(playlist)-1:
        index += 1
        play_song()

title1 = Label(screen, text = "No Songs Loaded", bg = "SpringGreen3", fg = "gray13", font = ("times", 16, "bold"))
title1.place(x = 12, y = 30)

load = Button (screen, text = " Load ⏏ ", bg = "gray67", fg = "gray13", font = ("times", 16, "bold"), command = load_songs)
load.place(x = 25, y = 150)

prev = Button (screen, text = " Prev ⏮ ", bg = "gray67", fg = "gray13", font = ("times", 16, "bold"), command = prev_song)
prev.place(x = 174, y = 150)

play = Button (screen, text = " Play ▶ ", bg = "gray67", fg = "gray13", font = ("times", 16, "bold"), command = play_song)
play.place(x = 34, y = 225)

pause = Button (screen, text = " Pause ⏸ ", bg = "gray67", fg = "gray13", font = ("times", 16, "bold"), command = pause_song)
pause.place(x =174, y = 225)

stop = Button (screen, text = " Stop ⏹ ", bg = "gray67", fg = "gray13", font = ("times", 16, "bold"), command = stop_song)
stop.place(x = 28, y = 300)

next = Button (screen, text = " Next ⏭ ", bg = "gray67", fg = "gray13", font = ("times", 16, "bold"), command = next_song)
next.place(x = 174, y = 300)

title2 = Label(screen, text = " Volume ", bg = "SpringGreen3", fg = "gray13", font = ("times", 15, "bold"))
title2.place(x = 112, y = 377)

def set_volume(vol):
    volume = float(vol)/100
    pygame.mixer.music.set_volume(volume)
    
volume = Scale(screen, from_ = 0, to = 100, orient = HORIZONTAL, command = set_volume)
volume.place(x = 99, y = 425)

screen.mainloop()
