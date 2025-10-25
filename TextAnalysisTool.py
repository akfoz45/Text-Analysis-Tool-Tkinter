import tkinter as tk

def delete():
    text_widget.delete("1.0", "end")

    label_word_count.config(text="Total Word Count: 0")
    label_character_count.config(text="Total Character Count: 0")
    label_most_frequent_word.config(text="Most Frequent Word: -")


def analyze():
    text = text_widget.get("1.0", "end-1c")
    if not text.strip():
        label_word_count.config(text="Total Word Count: 0")
        label_character_count.config(text="Total Character Count: 0")
        label_most_frequent_word.config(text="Most Frequent Word: -")
        return

    number_of_character = len(text)
    
    word_list = text.split()
    number_of_word = len(word_list)

    label_word_count.config(text=f"Total Word Count: {number_of_word}")
    label_character_count.config(text=f"Total Character Count: {number_of_character}")

    cleaned_word_list = []

    for word in word_list:
        lower_words = word.lower()
        cleaned_word = lower_words.strip(".,?!")
        if cleaned_word:
            cleaned_word_list.append(cleaned_word)

    word_count = {}

    for word in cleaned_word_list:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    
    most_of_word = max(word_count, key=word_count.get)
    count = word_count[most_of_word]

    label_most_frequent_word.config(text=f"Most Frequent Word: '{most_of_word}' ({count} times)")

    

window = tk.Tk()
window.title("Text Analysis Tool")
window.geometry("350x650")

title_label = tk.Label(text="Enter your Text:", font=("Arial", 10))
title_label.pack(pady=25)

text_widget = tk.Text(window, height=20, width=35)
text_widget.pack(pady=5)

analysis_button = tk.Button(window, text="Start Analysis", command=analyze)
analysis_button.pack(pady=30)

label_word_count = tk.Label(window, text="Total Word Count: ")
label_word_count.pack(pady=5)

label_character_count = tk.Label(window, text="Total Character Count: ")
label_character_count.pack(pady=5)

label_most_frequent_word = tk.Label(window, text="Most Frequent Word: ")
label_most_frequent_word.pack(pady=5)

delete_button = tk.Button(text="Delte", command=delete)
delete_button.pack(pady=5)

window.mainloop()