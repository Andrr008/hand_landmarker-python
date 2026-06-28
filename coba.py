# pyrefly: ignore [missing-import]
import pygame


def soundPlay(soundName):
    pygame.mixer.init()
    pygame.mixer.music.load(soundName)

    pygame.mixer.music.play()

    # Jaga agar skrip tetap berjalan selama musik berbunyi
    import time
    while pygame.mixer.music.get_busy():
        time.sleep(1)

if __name__ == "__main__":
    soundPlay("hidup-jokowi.mp3")
