class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Tkinter Quiz")
        self.root.geometry("700x500")
        
        self.current_q = 0
        self.score = 0
        self.selected = tk.IntVar()
        
        self.question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=680, justify="left")
        self.question_label.pack(pady=20)

        self.option_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(root, text="", variable=self.selected, value=i,
                                font=("Arial", 12), anchor="w", justify="left")
            rb.pack(fill="x", padx=50, pady=5)
            self.option_buttons.append(rb)

        self.explanation_label = tk.Label(root, text="", font=("Arial", 11), fg="gray")
        self.explanation_label.pack(pady=10)

        self.next_btn = tk.Button(root, text="Next", command=self.next_question,
                                  font=("Arial", 12), bg="#4287f5", fg="white")
        self.next_btn.pack(pady=20)

        self.load_question()

    def load_question(self):
        q = questions[self.current_q]

        self.question_label.config(text=f"Q{self.current_q+1}: {q['question']}")
        self.selected.set(-1)
        self.explanation_label.config(text="")

        for i, opt in enumerate(q["options"]):
            self.option_buttons[i].config(text=opt, fg="black")

    def next_question(self):
        answer = self.selected.get()

        if answer == -1:
            messagebox.showwarning("Select an option", "Please choose an answer before continuing.")
            return
        
        correct_index = questions[self.current_q]["correct"]

        if answer == correct_index:
            self.score += 1
            explanation_text = "✓ Correct!\n" + questions[self.current_q]["explanation"]
            self.explanation_label.config(text=explanation_text, fg="green")
        else:
            explanation_text = "✗ Incorrect\n" + questions[self.current_q]["explanation"]
            self.explanation_label.config(text=explanation_text, fg="red")

        self.current_q += 1

        if self.current_q >= len(questions):
            self.show_results()
        else:
            self.root.after(1200, self.load_question)

    def show_results(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        percent = round((self.score / len(questions)) * 100)

        result_text = f"You scored {self.score} out of {len(questions)}\n\nPercentage: {percent}%"

        result_label = tk.Label(self.root, text=result_text, font=("Arial", 16))
        result_label.pack(pady=40)

        retry_btn = tk.Button(self.root, text="Try Again", font=("Arial", 14),
                              command=self.reset_quiz, bg="#28a745", fg="white")
        retry_btn.pack(pady=20)

    def reset_quiz(self):
        self.current_q = 0
        self.score = 0
        
        for widget in self.root.winfo_children():
            widget.destroy()

        self.__init__(self.root)


# ---------------------- RUN APP ----------------------

root = tk.Tk()
app = QuizApp(root)
root.mainloop()