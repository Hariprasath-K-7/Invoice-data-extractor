import os
from os import path
import pymupdf
import csv
from tkinter.filedialog import askdirectory
from tkinter import messagebox

#Extracting datas from pdf
def pdf_extractor(Pfile_path):
    pdf = pymupdf.open(Pfile_path)
    
    for page in pdf: #pdf will give whole document, so this loop will iterate pages
        line=[line_data.strip() for line_data in page.get_text().splitlines()]

    datas={
        'File Name': file.split('.')[0], #file name teken from global variable without extension
        'Invoice No': "",
        'Invoice Date': "",
        'Tot. Bill Amount': "",
        'Total in Words': ""
    }
    
    
    try:
        datas['Invoice No']=line[line.index('Invoice No.')+2].split(':')[1].strip()
        datas['Invoice Date']=line[line.index('Invoice No.')+3].split(':')[1].strip()
        datas['Tot. Bill Amount']=line[line.index("Tot. Bill Amount")+1].split(':')[1].strip()
        datas['Total in Words']=line[line.index("Total in Words")+1].split(':')[1].strip()
        
    except ValueError as e:
        return datas
    
    except Exception as e:
        messagebox.showerror("Error",e)
        return datas
    
    return datas


#writing datas into csv file
def datas_to_csv(list_items):
    with open('Sales invoice data.csv','w',newline='') as csv_file:
        writer = csv.DictWriter(csv_file,fieldnames=['File Name','Invoice No','Invoice Date','Tot. Bill Amount','Total in Words'])
        writer.writeheader()
        for data in list_items:
            writer.writerow(data)
    
    messagebox.showinfo("Successfull","Your Sales data ready!")

           

# main function
def main():
    invoice_path = askdirectory(title="Select invoice folder") #files must be in pdf format
    global file #for accessing file name


    files_path = os.listdir(invoice_path)
    pdf_files = [file for file in files_path if path.isfile(path.join(invoice_path,file)) and file.split('.')[1]=="pdf" ]

    #print(pdf_files)

    if files_path==[] or pdf_files==[] :
        messagebox.showerror("Empty Folder","Files Not Found")
    
    else:
        final_data = []
        for file in pdf_files:
            invoice_fullpath = os.path.normpath(path.join(invoice_path,file))
            final_data.append(pdf_extractor(invoice_fullpath))

        #print(final_data)
        datas_to_csv(final_data)
    




if __name__=="__main__":
    main()
