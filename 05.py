import tkinter as tk

def caesar_cypher():
    
    message = entry_message.get()
    key = int(entry_key.get())
    choice = var_choice.get()

    result = ""

    if choice == 'Decrypt':
            key = -key
        
    for char in message:
    
        if char.isupper():
            result += chr((ord(char) + key - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + key - 97) % 26 + 97)
        else: 
            result += char
        
    label_result.config(text="Result: " + result)

root = tk.Tk()
root.title("Caesar Cypher")
root.geometry("350x250")

tk.Label(root, text = "Enter Message: ").pack()
entry_message = tk.Entry(root, width=30)
entry_message.pack()

tk.Label(root, text="Enter key: ").pack()
entry_key = tk.Entry(root, width = 10)
entry_key.pack()

var_choice = tk.StringVar(value = "Encrypt")
tk.Radiobutton(root, text='Encrypt', variable=var_choice, value="Encrypt").pack()
tk.Radiobutton(root, text="Decrypt", variable=var_choice, value="Decrypt").pack()

tk.Button(root, text='Run Cypher', command=caesar_cypher).pack(pady=10)

label_result = tk.Label(root, text='Result: ')
label_result.pack()

root.mainloop()        
    



