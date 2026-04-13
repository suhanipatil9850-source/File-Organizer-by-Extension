from flask import Flask, render_template, request

from i import organize_files

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    folder_path = ""

    if request.method == "POST":
        folder_path = request.form.get("folder_path", "").strip()

        if not folder_path:
            error = "Please enter a folder path."
        else:
            try:
                result = organize_files(folder_path)
            except Exception as exc:
                error = str(exc)

    return render_template("index.html", result=result, error=error, folder_path=folder_path)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
