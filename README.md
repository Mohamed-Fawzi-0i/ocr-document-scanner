# OCR Document Scanner

A small Streamlit app. You upload a photo or a scan of a document, it runs the
image through Tesseract OCR, and it shows the fields it recognises: the value
written next to each label it knows. The full recognised text is shown under
the fields, so you can always see what the OCR actually read.

## Fields it looks for

| Field             | Labels it accepts (not the full list)                          |
| ----------------- | -------------------------------------------------------------- |
| Organization Name | organization name, organization, company, company name, employer |
| Name              | name, full name, employee name, student name                    |
| ID                | id, id number, employee id, student id, national id             |
| Position          | position, job title, title, role                                |
| Department        | department, dept, section, faculty                              |
| Date              | date, hire date, issue date, issued on                          |

The exact lists are in `FIELDS` at the top of `OCR.py`. Add the wording your own
documents use and the app will pick it up. Arabic labels are included in those
lists too.

## What you need

1. **Python 3.9 or newer.**
2. **The Tesseract OCR engine.** This is a separate program, not a Python
   package, and the app will not run without it.
   - Windows: install it with the installer from the UB Mannheim builds
     (https://github.com/UB-Mannheim/tesseract/wiki). The default location is
     `C:\Program Files\Tesseract-OCR`.
   - macOS: `brew install tesseract`
   - Debian/Ubuntu: `sudo apt-get install tesseract-ocr`
   - Arabic documents: also install the Arabic language data
     (`tesseract-ocr-ara` on Debian/Ubuntu). The app uses it automatically when
     it is installed, and reads English only when it is not.
3. **The Python packages:**

   ```
   pip install -r requirements.txt
   ```

Tesseract has to be on your `PATH`. If it is not, for example because you
installed it in the default Windows location and did not add it to `PATH`,
uncomment the `pytesseract.pytesseract.tesseract_cmd` line at the top of
`OCR.py` and set it to where `tesseract.exe` actually is.

## Run

```
pip install -r requirements.txt
streamlit run OCR.py
```

Streamlit prints a local address, usually http://localhost:8501. Open it and
upload a `.jpg`, `.jpeg` or `.png` image.

## How the fields are found

1. Tesseract turns the image into text, and the text is split into lines.
2. For each field, every label in its list is tried at the **start of a line**.
   Matching ignores case and extra spaces, and the colon (or a dash) between the
   label and the value is optional. So `Name: Ahmed`, `NAME   Ahmed` and
   `name - Ahmed` all match.
3. The value is the rest of that line. The first line that matches wins.
4. If no line matches, the field shows `not found`. Nothing raises, and the rest
   of the fields are still shown.
5. Longer labels are tried before shorter ones, so `Employee Name` wins over
   `Name`, and a short label such as `id` does not match inside a word like
   `identity`.

Because the fields are found by their labels, the order of the fields on the
page does not matter, and a longer or shorter document does not shift anything.

## Limitations

- **The label has to be on the same line as the value, in wording the lists
  know.** A label on one line with the value below it is not found, and a
  document that says `Surname` or `Designation` instead of `Name` or `Position`
  needs those words added to `FIELDS`.
- **A letterhead with no label is not an organization name.** If the page just
  starts with `SMART SOLUTIONS COMPANY`, the Organization Name field shows
  `not found`, because nothing on that line says what it is.
- **Handwriting is not read.** Tesseract is built for printed text; a handwritten
  form will mostly produce noise, and fields whose label the noise breaks will
  come back as `not found`.
- OCR quality still depends on the scan: a blurry, skewed or low-resolution
  image can turn `Name:` into `Narne:` and the field is then missed.
- Only the first match is used, and nothing checks that a value is plausible.

## Licence

MIT, see [LICENSE](LICENSE).
