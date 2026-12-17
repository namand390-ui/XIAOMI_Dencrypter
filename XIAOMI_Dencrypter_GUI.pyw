from tkinter import * # type: ignore

root = Tk()

root.geometry("800x500")
root.maxsize(width=800, height=500)
root.minsize(width=800, height=500)
root.config(background="#282828")
root.title("XIAOMI Dencrypter")
icon = PhotoImage(file="assets&icons/Glowing Xiaomi Mi Icon.png")
root.iconphoto(True, icon)
bgcolor = "#282828"
heading = Label(root, text="XIOAMI_DENCRYPTER", fg="#E76909", takefocus=1, highlightcolor="#11DD07", font=("LUCIDA", 20), background=bgcolor)
heading.pack(pady=10)
label = Label(root, text="Enter your file path:", background=bgcolor,fg="#FFFFFF", font=(5)) # type: ignore
label.pack(pady=10)
entry = Entry(root, width=40, border=2, font=("#000000", 12))
entry.pack(pady=5, ipady=8)
btn = Button(fg="#EF6565", bg="#91FF00", text="Decrypt images")
btn.pack(pady=10)

root.mainloop()