from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
window = Tk()
window.title("Codingal's Text Editor")
window.geometry("600x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)
def open_file():
    
    filepath = askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return
    texteditor.delete(1.0,END)
    with open(filepath,"r")as inputfile:
        contains=inputfile.read()
        texteditor.insert(END,contains)
        inputfile.close()
        window.title("codingal.editor",filepath)
def save_file():
    
    filepath = asksaveasfilename(defaultextension="txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return
    
    with open(filepath,"w")as inputfile:
        contains=texteditor.get(1.0,END)
        inputfile.write(contains)
        inputfile.close()
        window.title("codingal.editor",filepath)
texteditor=Text(window)
F1=Frame(window,relief=SUNKEN,borderwidth=6)
B1=Button(F1,text="open",command=open_file)
B2=Button(F1,text="save as",command=save_file)
B1.grid(row=0,column=0,sticky="ew")
B2.grid(row=1,column=0,sticky="ew")
F1.grid(row=0,column=0,sticky="ns")
texteditor.grid(row=0,column=1,sticky="nsew")
window.mainloop()