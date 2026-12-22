# OCR Document Scanner

A small Streamlit app. You upload a photo or a scan of a document, it runs the
image through Tesseract OCR, splits the recognised text into lines and prints a
few of those lines as fields:

- **Organization Name**: the first two lines of text, joined
- **Name**: the ninth line of text
- four more lines, printed without a label: lines 4, 5, 6 and 7

It reads one kind of document: the layout the line numbers were written for.
It is not a general document parser. See [Limitations](#limitations).

## What you need

1. **Python 3.9 or newer.**
2. **The Tesseract OCR engine.** This is a separate program, not a Python
   package, and the app will not run without it.
   - Windows: install it with the installer from the UB Mannheim builds
     (https://github.com/UB-Mannheim/tesseract/wiki). The default location is
     `C:\Program Files\Tesseract-OCR`.
   - macOS: `brew install tesseract`
   - Debian/Ubuntu: `sudo apt-get install tesseract-ocr`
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

## How the fields are read

There is no field detection and no parsing. The app takes the plain text that
Tesseract returns, splits it on line breaks with `text.splitlines()`, and prints
fixed positions in that list:

| Printed as          | List positions (0-based) |
| ------------------- | ------------------------ |
| `Organization Name` | `[0]` and `[1]`, joined  |
| `Name`              | `[8]`                    |
| unlabelled          | `[3]`, `[4]`, `[5]`, `[6]` |

## Limitations

- **It assumes a fixed layout.** The line numbers above only line up with the
  document the app was written for. On a document with a different header, a
  logo, extra address lines or a different order of fields, the values printed
  under "Organization Name", "Name" and the four unlabelled lines will be the
  wrong lines, or empty.
- **Tesseract's line numbering is not stable.** Blank space between blocks of
  text can come back as empty strings in the list, and a line that wraps
  becomes two entries. Both shift every position after them, so the same code
  can read a document correctly and then read the same document wrongly after a
  small change in spacing or scan quality.
- **Fewer than 9 lines raises an error.** `text_list[8]` has no guard: a short
  document, or a scan where Tesseract finds only a few lines, raises
  `IndexError: list index out of range` and the app shows the traceback.
- OCR quality depends on the image: resolution, lighting, skew and handwriting
  all change the text, and nothing here checks or scores the result.

Reading fields by their line number is the honest description of what this
does. If you need it to work on other documents, the next step would be to find
fields by their labels in the text instead of by their position.

## Licence

MIT, see [LICENSE](LICENSE).
