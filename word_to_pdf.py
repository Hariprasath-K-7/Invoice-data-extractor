import win32com.client
import os
from os import path
from tkinter.filedialog import askdirectory
from tkinter import messagebox


#for converting word file to pdf
def doc_to_pdf(doc_path, pdf_path):
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False

    #print(dir(word))

    try:
        doc = word.Documents.Open(doc_path)
        doc.SaveAs(pdf_path, FileFormat=17)  # 17 = wdFormatPDF
        doc.Close()
        word.Quit()
    except Exception as e:
        error_log.append(e)


def main():

    doc_path=askdirectory(title="Select Word Folder")
    files_path=os.listdir(doc_path)

    global error_log

    error_log=[]

    word_files= [file for file in files_path if path.isfile(path.join(doc_path,file)) and (file.split('.')[1]=="docx" or file.split('.')[1]=="doc") ]

    if files_path==[] or word_files==[] :
        messagebox.showerror("Empty Folder"," Word Files Not Found")

    else:
        pdf_path=askdirectory(title="Select PDF Folder")

        #messagebox.showinfo("word files",word_files)
        messagebox.showwarning("Wait...","Converter in progress. Please wait until a success message appears. ***Don't close the main window*** Click 'Ok' to Start")

        for docs in word_files:
            doc_fullpath=os.path.normpath(path.join(doc_path,docs))
            pdf_fullpath=os.path.normpath(path.join(pdf_path,docs.split(".")[0]+".pdf"))
            doc_to_pdf(doc_fullpath,pdf_fullpath)
            
            
        messagebox.showinfo("Successfull","Successfully converted to pdf")

        if error_log!=[]:
            with open("error.txt",'a') as f:
                for index,error in enumerate(error_log):
                    f.write(str(index))
                    f.write(f"{str(error)}\n")

        




if __name__=="__main__":
    main()