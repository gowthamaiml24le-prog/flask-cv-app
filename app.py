from flask import Flask, render_template, request
import cv2
import os

app = Flask(__name__)

# Create static folder automatically if not exists
UPLOAD_FOLDER = "static"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "image" not in request.files:
            return "No file uploaded"

        file = request.files["image"]

        if file.filename == "":
            return "No selected file"

        # Save uploaded file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Read image
        img = cv2.imread(filepath)

        if img is None:
            return "Invalid image file"

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        output_filename = "gray_" + file.filename
        output_path = os.path.join(app.config["UPLOAD_FOLDER"], output_filename)

        cv2.imwrite(output_path, gray)

        return render_template("index.html", output_image=output_path)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)