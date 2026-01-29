from tkinter import Tk, filedialog

def browse_image():
    root = Tk()
    root.withdraw()  # hide main window

    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[
            ("Image Files", "*.png *.jpg *.jpeg *.bmp")
        ]
    )

    return file_path
