from tkinter import filedialog, messagebox
from pdf2docx import Converter
import img2pdf
from tkinter import *

# Initialize main window
window = Tk()
window.title('Converter App')
window.state('zoomed')  # Set window to full screen
window.config(background='skyblue4')

# Pdf to Docx conversion function
def PdfToDocxFunc():
    global file_path
    pdf_file = f'{file_path}'
    docx_file = f'New.docx'
    cv = Converter(pdf_file=pdf_file)  # Initialize converter
    cv.convert(docx_filename=docx_file)  # Perform conversion
    messagebox.showinfo(title='Info', message="Successfully created!\nAs 'New.docx' in folder.")
    cv.close()  # Close the converter object

    # Reset after conversion
    str_var.set(" ")
    file_path = ""

# Img to Pdf conversion function
def ImgToPdfFunc():
    global file_path
    with open(f'New.pdf', "wb") as f:
        f.write(img2pdf.convert(f'{file_path}'))  # Convert Image to PDF
        messagebox.showinfo(title='Info', message="Successfully created!\nAs 'New.pdf' in folder.")

    # Reset after conversion
    str_var.set(" ")
    file_path = ""

# Dictionary of conversion options
values = {
    "Pdf to Docx": PdfToDocxFunc,
    "Img to Pdf": ImgToPdfFunc,
}

# Create radio buttons for conversion options
str_var = StringVar(value=" ")  # Default value for radio buttons
top_margin = 100  # Top margin for the radio buttons
frame = Frame(window)
frame.pack(side='top', pady=top_margin, anchor='center')

lbl_radiobuttons=Label(text='Select A Option:',bg='skyblue4',fg='white',font=('Arial',11,'bold')).pack(pady=5)
# Add radio buttons for conversion options
for text, value in values.items():
    Radiobutton(window, text=text, variable=str_var, value=text, font=('Arial', 11, 'bold'), bg='palegreen3').pack(pady=5)

# Start function to handle file selection and conversion
def Start():
    global file_path
    try:
        option = str_var.get()

        # File selection based on conversion type
        if option == "Pdf to Docx":
            file_path = filedialog.askopenfilename(title='Select A File', filetypes=[("PDF Files", "*.pdf")])
        elif option == "Img to Pdf":
            file_path = filedialog.askopenfilename(title='Select A File', filetypes=[("Image Files", "*.png")])

        values[option]()  # Call the selected conversion function

    except:
        messagebox.showinfo(title='Error', message='Please select a valid file!')
        str_var.set(" ")  # Reset
        file_path = ""

# Add a label to show the button text
photo_btn = PhotoImage(file='selectfileimg.png')  # Load image for the button
photo_btn = photo_btn.subsample(14, 15)  # Resize the image
lbl_photo = Label(text='Select A File:',bg='skyblue4',fg='white',font=('Arial',11,'bold')).pack(pady=10)  # Label for the file selection button

# Button to initiate file selection and conversion
btn_start = Button(window, text='Select A File', image=photo_btn, command=Start).pack()

# Run the main event loop
window.mainloop()
