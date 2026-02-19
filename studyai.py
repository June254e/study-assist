import tkinter as tk
from tkinter import filedialog, messagebox

import openai

openai.api_key = "YOUR_API_KEY"

# Store notes
notes = {}


# --- Functions ---
def add_notes_manual():
    topic = topic_entry.get()
    content = note_text.get("1.0", tk.END).strip()
    if topic and content:
        notes[topic] = content
        messagebox.showinfo("Success", f"Notes for '{topic}' added!")
        topic_entry.delete(0, tk.END)
        note_text.delete("1.0", tk.END)
    else:
        messagebox.showwarning("Error", "Please enter topic and notes!")


def add_notes_file():
    topic = topic_entry.get()
    if not topic:
        messagebox.showwarning("Error", "Please enter topic!")
        return

    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "r") as file:
            content = file.read()
            notes[topic] = content
            messagebox.showinfo("Success", f"Notes for '{topic}' added from file!")


def ask_question():
    topic = topic_entry.get()
    question = question_entry.get()
    if topic not in notes:
        messagebox.showwarning("Error", "Topic not found!")
        return
    context = notes[topic]
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=f"Context: {context}\n\nQuestion: {question}\nAnswer:",
        max_tokens=150,
    )
    answer = response.choices[0].text.strip()
    messagebox.showinfo("Answer", answer)


def summarize_notes():
    topic = topic_entry.get()
    if topic not in notes:
        messagebox.showwarning("Error", "Topic not found!")
        return
    context = notes[topic]
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=f"Summarize the following notes concisely:\n{context}",
        max_tokens=100,
    )
    summary = response.choices[0].text.strip()
    messagebox.showinfo("Summary", summary)


def generate_quiz():
    topic = topic_entry.get()
    if topic not in notes:
        messagebox.showwarning("Error", "Topic not found!")
        return
    context = notes[topic]
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=f"Generate 3 multiple-choice questions (with 4 options each) from these notes:\n{context}",
        max_tokens=250,
    )
    quiz = response.choices[0].text.strip()
    messagebox.showinfo("Quiz", quiz)


# --- GUI ---
root = tk.Tk()
root.title("AI Study Buddy")
root.geometry("600x600")

# Topic
tk.Label(root, text="Topic:").pack()
topic_entry = tk.Entry(root, width=50)
topic_entry.pack(pady=5)

# Notes Text
tk.Label(root, text="Type Notes Here:").pack()
note_text = tk.Text(root, height=10, width=70)
note_text.pack(pady=5)

# Buttons
tk.Button(root, text="Add Notes (Manual)", command=add_notes_manual).pack(pady=5)
tk.Button(root, text="Add Notes (File)", command=add_notes_file).pack(pady=5)

# Question Entry
tk.Label(root, text="Ask a Question:").pack()
question_entry = tk.Entry(root, width=50)
question_entry.pack(pady=5)
tk.Button(root, text="Get Answer", command=ask_question).pack(pady=5)

# Summarize & Quiz
tk.Button(root, text="Summarize Notes", command=summarize_notes).pack(pady=5)
tk.Button(root, text="Generate Quiz", command=generate_quiz).pack(pady=5)

root.mainloop()
