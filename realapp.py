from tkinter import * # type: ignore

root = Tk()
root.geometry("800x500")
root.maxsize(width=800, height=500)
root.minsize(width=800, height=500)
root.config(background="#282828")
root.title("XIAOMI Dencrypter")
root.iconbitmap("assets&icons/Glowing Xiaomi Mi Icon.png")
bgcolor = "#282828"
heading = Label(root, text="XIOAMI_DENCRYPTER", fg="#E76909", takefocus=1, highlightcolor="#11DD07", font=("LUCIDA", 20), background=bgcolor)
heading.pack(pady=10)
label = Label(root, text="Enter your file path:", background=bgcolor,fg="#FFFFFF", font=(5)) # type: ignore
label.pack(pady=10)
entry = Entry(root, width=90, border=2, font=("#000000", 10))
entry.pack(pady=5, ipady=8)
btn = Button(fg="#EF6565", bg="#91FF00", text="Decrypt images")
btn.pack(pady=5)
filepath = entry.get()
label2 = Label(root, text=filepath, fg="#FFFFFF", width=90, height=2)
label2.pack()
root.mainloop()