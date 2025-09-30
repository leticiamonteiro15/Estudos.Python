#Faça um programa em python que abre e reproduza um aúdio de um arquivo MP3
import pygame
pygame.init()
pygame.mixer.music.load('desafio21.mp3')
pygame.mixer.music.play()
pygame.event.wait()