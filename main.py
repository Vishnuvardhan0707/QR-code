from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import StreamingResponse
import qrcode
import io

app = FastAPI(title="QR Code Generator API")

@app.get("/generate-qr")
async def generate_qr(text: str = Query(..., min_length=1, description="The text to convert to a QR code")):
    """
    Generates a QR code from the provided text and returns it as a PNG image.
    """
    try:
        # Generate the QR code using the qrcode library
        # box_size controls pixels per box, border controls thickness
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(text)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image to an in-memory buffer
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        
        # Reset the file pointer to the beginning of the buffer
        img_byte_arr.seek(0)

        # Return the image as a streaming response
        return StreamingResponse(img_byte_arr, media_type="image/png")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating QR code: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)