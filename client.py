import socket
import pygame
import math
import tkinter as tk
from tkinter import ttk
import tkinter.messagebox

colors = ['Maroon', 'DarkRed', 'FireBrick', 'Red', 'Salmon', 'Tomato', 'Coral', 'OrangeRed', 'Chocolate', 'SandyBrown',
          'DarkOrange', 'Orange', 'DarkGoldenrod', 'Goldenrod', 'Gold', 'Olive', 'Yellow', 'YellowGreen', 'GreenYellow',
          'Chartreuse', 'LawnGreen', 'Green', 'Lime', 'SpringGreen', 'MediumSpringGreen', 'Turquoise',
          'LightSeaGreen', 'MediumTurquoise', 'Teal', 'DarkCyan', 'Aqua', 'Cyan', 'DeepSkyBlue',
          'DodgerBlue', 'RoyalBlue', 'Navy', 'DarkBlue', 'MediumBlue']
name = ''
color = ''


def login():
    global name
    name = row.get()
    if name and color:
        root.destroy()
        root.quit()
    else:
        tk.messagebox.showerror(title="Ошибка", message="Ты не выбрал цвет или не ввёл имя!")


def scroll(event):
    global color
    color = combo.get()
    style.configure("TCombobox", fieldbackground=color, background="white")


def draw_text(x, y, r, text):
    font = pygame.font.Font(None, r // 2)
    text = font.render(text, True, 'black')
    rect = text.get_rect(center=(x, y))
    screen.blit(text, rect)


def find(info: str):
    first = None
    for index, value in enumerate(info):
        if value == '<':
            first = index
        elif value == '>' and first is not None:
            second = index
            result = info[first + 1: second]
            return result
    return ''


def draw_bacterias(info: list[str]):
    for num, bact in enumerate(info):
        info = bact.split(' ')
        x = int(info[0])
        y = int(info[1])
        size = int(info[2])
        color_ = info[3]
        pygame.draw.circle(screen, color_, (x, y), size)


root = tk.Tk()
root.title("Логин")
root.geometry("300x200")

style = ttk.Style()
style.theme_use('clam')

name_label = tk.Label(root, text="Введи свой никнейм:")
name_label.pack()

row = tk.Entry(root, width=30, justify="center")
row.pack()

color_label = tk.Label(root, text="Выбери цвет:")
color_label.pack()

combo = ttk.Combobox(root, values=colors, textvariable=color)
combo.bind("<<ComboboxSelected>>", scroll)
combo.pack()

name_btn = tk.Button(root, text="Зайти в игру", command=login)
name_btn.pack()

root.mainloop()

cl_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Настраиваем сокет
cl_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)  # Отключаем пакетирование
cl_socket.connect(('127.0.0.1', 10000))

# Отправляем цвет и имя
cl_socket.send(("color:<" + name + "," + color + ">").encode())

pygame.init()

WIDTH = 800
HEIGHT = 600
CENTER = (WIDTH // 2, HEIGHT // 2)
old = (0, 0)
radius = 75

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('амёба номер 67')

client_works = True

while client_works:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            client_works = False
        if pygame.mouse.get_focused():
            pos = pygame.mouse.get_pos()
            vector = pos[0] - CENTER[0], pos[1] - CENTER[1]
            lenv = math.sqrt(vector[0] ** 2 + vector[1] ** 2)
            vector = (vector[0] / lenv, vector[1] / lenv)
            if lenv <= radius:
                vector = (0, 0)
            if vector != old:
                old = vector
                msg = f'<{vector[0]},{vector[1]}>'
                cl_socket.send(msg.encode())
    data = cl_socket.recv(1024).decode()
    # сначала получаем информацию от сервера с помощью recv, затем расшифровываем с помощью decode.
    print(data)
    data = find(data).split(',')
    screen.fill('gray')
    if data != ['']:
        draw_bacterias(data)
    pygame.draw.circle(screen, color, CENTER, radius)
    draw_text(CENTER[0], CENTER[1], radius, name)
    pygame.display.update()

pygame.quit()
