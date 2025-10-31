from fastapi import FastAPI, UploadFile, HTTPException
from pdf2image import convert_from_path, exceptions
import pytesseract, tempfile, os

app = FastAPI()

@app.post("/ocr")
async def ocr(file: UploadFile):
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(await file.read())
            tmp.flush()
            images = convert_from_path(tmp.name)
            text = ""
            for img in images:
                text += pytesseract.image_to_string(img)
    except exceptions.PDFInfoNotInstalledError:
        raise HTTPException(status_code=500, detail="Poppler not installed")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(tmp.name):
            os.unlink(tmp.name)
    return {"text": text.strip()}
