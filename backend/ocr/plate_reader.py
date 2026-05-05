import easyocr

reader = easyocr.Reader(['en'])

def read_plate(img):
    try:
        results = reader.readtext(img)
        text = results[0][-2] if results else "Unknown"
        return text.replace(" ", "").upper()
    except:
        return "N/A"
