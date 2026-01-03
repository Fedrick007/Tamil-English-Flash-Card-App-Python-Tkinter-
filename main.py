from tkinter import * 
import pandas
import random
current_card = {}
to_learn = {}
BACKGROUND_COLOR = "#B1DDC6"

try:
    data = pandas.read_csv(r"C:/Fedrick Samuel/Python Projects/Flash_Card_Project/data/Tamil_English_words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv(r"C:/Fedrick Samuel/Python Projects/Flash_Card_Project/data/Tamil_English_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")

def move_card():
    global current_card, flip_timer
    current_card = random.choice(to_learn)
    window.after_cancel(flip_timer)

    canvas.itemconfig(title_text, text="Tamil", fill="black")
    canvas.itemconfig(word_text, text=current_card["Tamil"], fill="black")
    canvas.itemconfig(card_background, image=card_front_img)
    flip_timer = window.after(3000, flip_card)    

def flip_card():
    canvas.itemconfig(title_text, text="English", fill="white")
    canvas.itemconfig(word_text, text=current_card["English"], fill="white")
    canvas.itemconfig(card_background, image=card_back_img)

def is_known():
    to_learn.remove(current_card)
    data = pandas.DataFrame(to_learn)
    data.to_csv(r"C:/Fedrick Samuel/Python Projects/Flash_Card_Project/data/Tamil_English_words_to_learn.csv", index=0)
    move_card()


window = Tk()
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
flip_timer = window.after(3000, flip_card)

card_front_img = PhotoImage(file= r"C:/Fedrick Samuel/Python Projects/Flash_Card_Project/images/card_front.png")
card_back_img = PhotoImage(file= r"C:/Fedrick Samuel/Python Projects/Flash_Card_Project/images/card_back.png")
canvas = Canvas(width=800, height=526)
card_background = canvas.create_image(400, 263, image=card_front_img)
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)

title_text = canvas.create_text(400, 150, text="title", font=("Ariel", 40, "italic"))
word_text = canvas.create_text(400, 263, text="word", font=("Ariel", 50, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

move_card()





cross_button_img = PhotoImage(file=r"C:/Fedrick Samuel/Python Projects/Flash_Card_Project/images/wrong.png")
cross_button = Button(image=cross_button_img, highlightthickness=0, command=move_card)
cross_button.grid(column=0, row=1)

check_button_img = PhotoImage(file=r"C:/Fedrick Samuel/Python Projects/Flash_Card_Project/images/right.png")
check_button = Button(image=check_button_img, highlightthickness=0, command=is_known)
check_button.grid(column=1, row=1)



window.mainloop()
