from flask import Flask, render_template, flash, request, redirect
import os
from .plotPaddock import plot_paddock


def create_app():

    # define a couple constants
    UPLOAD_FOLDER = "./uploaded_files"
    ALLOWED_EXTENSIONS = {"json", "geojson"}

    # create and configure the app
    app = Flask(__name__, template_folder="templates")

    # set the app's upload folder
    app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

    # initialise a simple upload page
    @app.route("/", methods=["GET", "POST"])
    def upload():
        # return 'Hello, World!'
        return render_template("base.html")

    # check that we are only uploading json/GeoJSON files
    def allowed_file(filename):
        return (
            "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
        )

    @app.route("/upload_file", methods=["GET", "POST"])
    def upload_file():
        if request.method == "POST":
            # check if the post request has the file part
            if "file" not in request.files:
                flash('No file part')
                return redirect(request.url)
            file = request.files["file"]
            # If the user does not select a file, the browser submits an
            # empty file without a filename.
            if file.filename == "":
                flash("No selected file")
                return redirect(request.url)
            # If user has uploaded correct file type, visualise it
            if file and allowed_file(file.filename):
                filename = file.filename
                file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
                plot = plot_paddock(filename=filename)
                return render_template("paddockAnalyser.html", plot_paddock=plot)
        return render_template("base.html")

    return app
