import tkinter as tk
from PIL import ImageTk, Image
from tkinter import messagebox

current_image = None

def clear_image():
    global current_image
    if current_image is not None:
        image_label.configure(image=None)
        current_image = None

def show_zap_sign():
    global current_image
    img = Image.open('zap.png')
    photo = ImageTk.PhotoImage(img)
    image_label.configure(image=photo)
    current_image = photo
    description_text.set("Запрещающие знаки указывают на запрет определенных действий водителям и пешеходам.")

def show_pred_sign():
    global current_image
    img = Image.open('pred.png')
    photo = ImageTk.PhotoImage(img)
    image_label.configure(image=photo)
    current_image = photo
    description_text.set("Предупреждающие знаки информируют участников движения о возможных опасностях впереди.")

def show_in_sign():
    global current_image
    img = Image.open('in.png')
    photo = ImageTk.PhotoImage(img)
    image_label.configure(image=photo)
    current_image = photo
    description_text.set("Информационные знаки предоставляют полезную информацию участникам дорожного движения.")

def show_red_light():
    clear_image()
    description_text.set("Красный сигнал светофора означает стоп. Нельзя переходить дорогу.")

def show_yellow_light():
    clear_image()
    description_text.set("Желтый сигнал предупреждает водителей и пешеходов о смене сигналов светофора.")

def show_green_light():
    clear_image()
    description_text.set("Зелёный сигнал разрешает движение, но только убедившись в отсутствии опасности.")

def show_reg_crossroad():
    clear_image()
    description_text.set("Регулируемый перекресток оснащен светофором или регулировщиком, следите за сигналами.")

def show_unreg_crossroad():
    clear_image()
    description_text.set("Нерегулируемый перекресток требует повышенного внимания и соблюдения приоритета дорог.")

def show_greeting():
    messagebox.showinfo("Добро пожаловать", "Приветствуем вас в программе обучения ПДД!")

def navigate_to(page_number):
    global current_page
    current_page = page_number
    display_current_page()

def display_current_page():
    pages[current_page]['func']()

pages = [
    {'label': 'Главная', 'func': lambda: None},
    {'label': 'Запрещающие знаки', 'func': show_zap_sign},
    {'label': 'Предупреждающие знаки', 'func': show_pred_sign},
    {'label': 'Информационные знаки', 'func': show_in_sign},
    {'label': 'Красный сигнал', 'func': show_red_light},
    {'label': 'Желтый сигнал', 'func': show_yellow_light},
    {'label': 'Зеленый сигнал', 'func': show_green_light},
    {'label': 'Регулируемый перекресток', 'func': show_reg_crossroad},
    {'label': 'Нерегулируемый перекресток', 'func': show_unreg_crossroad},
]

current_page = 0

root = tk.Tk()
root.title("Обучение правилам дорожного движения")

show_greeting()

menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
traffic_lights_menu = tk.Menu(menu_bar, tearoff=0)
crossroads_menu = tk.Menu(menu_bar, tearoff=0)
signs_menu = tk.Menu(menu_bar, tearoff=0)

file_menu.add_command(label="Новый урок")
file_menu.add_command(label="Сохранить прогресс")
file_menu.add_separator()
file_menu.add_command(label="Выход", command=root.quit)

traffic_lights_menu.add_command(label="Красный сигнал", command=lambda: navigate_to(4))
traffic_lights_menu.add_command(label="Желтый сигнал", command=lambda: navigate_to(5))
traffic_lights_menu.add_command(label="Зеленый сигнал", command=lambda: navigate_to(6))

crossroads_menu.add_command(label="Регулируемый перекресток", command=lambda: navigate_to(7))
crossroads_menu.add_command(label="Нерегулируемый перекресток", command=lambda: navigate_to(8))

signs_menu.add_command(label="Запрещающие знаки", command=lambda: navigate_to(1))
signs_menu.add_command(label="Предупреждающие знаки", command=lambda: navigate_to(2))
signs_menu.add_command(label="Информационные знаки", command=lambda: navigate_to(3))

menu_bar.add_cascade(label="Файл", menu=file_menu)
menu_bar.add_cascade(label="Светофоры", menu=traffic_lights_menu)
menu_bar.add_cascade(label="Перекрестки", menu=crossroads_menu)
menu_bar.add_cascade(label="Знаки", menu=signs_menu)

root.config(menu=menu_bar)

nav_frame = tk.Frame(root)
btn_back = tk.Button(nav_frame, text="Назад", command=lambda: navigate_to(current_page - 1) if current_page > 0 else None)
btn_next = tk.Button(nav_frame, text="Далее", command=lambda: navigate_to(current_page + 1) if current_page < len(pages)-1 else None)

btn_back.pack(side=tk.LEFT)
btn_next.pack(side=tk.LEFT)

nav_frame.pack(fill=tk.X)

image_label = tk.Label(root)
image_label.pack(pady=10)

description_text = tk.StringVar()
description_label = tk.Label(root, textvariable=description_text, justify='left', wraplength=500)
description_label.pack(pady=10)

display_current_page()

root.mainloop()

