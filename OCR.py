import re

import streamlit as st
from PIL import Image
import numpy as np
import pytesseract

# Tesseract must be installed and on PATH (see README). If it is installed
# somewhere else, point pytesseract at the binary, for example on Windows:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.title('Document Scanner Application')

# The fields the app looks for, and the labels a document might use for each
# one. Add your own labels to these lists to fit your documents. Matching
# ignores case and extra spaces, and the colon is optional.
FIELDS = [
    ('Organization Name', ['organization name', 'organization', 'organisation',
                           'company name', 'company', 'employer',
                           'الشركة', 'جهة العمل', 'المؤسسة']),
    ('Name', ['full name', 'employee name', 'student name', 'name',
              'الاسم', 'اسم']),
    ('ID', ['employee id', 'student id', 'national id', 'id number', 'id',
            'الرقم القومي', 'الرقم', 'رقم']),
    ('Position', ['job title', 'position', 'title', 'role',
                  'المسمى الوظيفي', 'الوظيفة']),
    ('Department', ['department', 'dept', 'section', 'faculty',
                    'القسم', 'الإدارة']),
    ('Date', ['hire date', 'issue date', 'issued on', 'date',
              'التاريخ', 'تاريخ']),
]

NOT_FOUND = 'not found'


def ocr_language():
    """Read English, and Arabic too when Tesseract has its Arabic data."""
    try:
        if 'ara' in pytesseract.get_languages(config=''):
            return 'eng+ara'
    except Exception:
        pass
    return 'eng'


def extract_text(img):
    text = pytesseract.image_to_string(img, lang=ocr_language())
    return text


def label_pattern(label):
    """A label matches at the start of a line, in any case, with any spacing
    and an optional colon or dash between it and the value."""
    words = [re.escape(word) for word in label.split()]
    # The lookahead stops a short label such as "id" matching "identity".
    return re.compile(r'^\s*' + r'\s*'.join(words) + r'(?![^\W\d_])\s*[:\-–—]?\s*(\S.*)$',
                      re.IGNORECASE)


def find_value(lines, labels):
    """Return the value written on the same line as the label, or NOT_FOUND."""
    patterns = [label_pattern(label) for label in sorted(labels, key=len, reverse=True)]
    for line in lines:
        for pattern in patterns:
            match = pattern.match(line)
            if match:
                # A line that is only the label and its colon has no value.
                value = match.group(1).strip().lstrip(':-\u2013\u2014').strip()
                if value:
                    return value
    return NOT_FOUND


upload = st.file_uploader('Please, Upload an Image', type=['jpg', 'png', 'jpeg'])

if upload is not None:
    img = Image.open(upload)
    image_array = np.array(img)
    st.image(img, use_container_width=True)
    text = extract_text(image_array)
    text_list = text.splitlines()

    for label, labels in FIELDS:
        st.write(label + ':', find_value(text_list, labels))

    st.subheader('Recognised text')
    st.text(text)
