import pyttsx3
import PyPDF2

with open("oop.pdf", "rb") as book:
    pdf_reader = PyPDF2.PdfReader(book) # it reads the book
    pages = len(pdf_reader.pages)
    reader = pyttsx3.init()
    starting_page = int(input())

    for i in range(starting_page - 1 , pages): # From starting page given by user to rest of the book
        page = pdf_reader.pages[1] # the page number [0 based]
        text = page.extract_text()
        reader.say(text)
        reader.runAndWait()