from tkinter import *
from tkinter.filedialog import askdirectory
from word_to_pdf import main as word2pdf
from invoice_to_csv import main as invoice2csv

root = Tk()
root.title('Sales Invoice Tool')
#root.iconbitmap(r"E:\Invoice data extractor\src\file.png")

#tools
main_frame = LabelFrame(root,text ="Home", padx=10,pady=10)
main_frame.pack(padx=10,pady=10)

word2pdf_button = Button(main_frame, text="Word to Pdf", command=word2pdf, padx=65, pady=50, bg="#315287", fg="#ffffff")
word2pdf_button.grid(row=0,column=0,padx=5,pady=5)

invoice2csv_button = Button(main_frame, text="Invoice Extractor", command=invoice2csv, padx=50, pady=50, bg="#378731", fg="#ffffff")
invoice2csv_button.grid(row=0,column=1,padx=5,pady=5)



if __name__=="__main__":
    root.mainloop()