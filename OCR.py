import streamlit as st
from PIL import Image
import numpy as np
import pytesseract

# Tesseract must be installed and on PATH (see README). If it is installed
# somewhere else, point pytesseract at the binary, for example on Windows:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.title('Document Scanner Application')


def extract_text(img):
    text = pytesseract.image_to_string(img)
    return text


upload = st.file_uploader('Please, Upload an Image', type=['jpg', 'png', 'jpeg'])

if upload is not None:
    img = Image.open(upload)
    image_array = np.array(img)
    st.image(img, use_container_width=True)
    text = extract_text(image_array)
    text_list = text.splitlines()
    st.write('Organization Name: ', text_list[0] + ' ' + text_list[1])
    st.write('Name: ', text_list[8])
    st.write(text_list[3])
    st.write(text_list[4])
    st.write(text_list[5])
    st.write(text_list[6])
