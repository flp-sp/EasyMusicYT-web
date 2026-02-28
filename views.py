from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory
from werkzeug.utils import secure_filename
from core.dowload import download
from core.singleDownload import downloadSingle
import os
import shutil

from ezmusic import app

@app.route("/",methods=['GET', 'POST'])
def index():
    if request.method == "POST":
        match request.form.get('selecttype'):
            case 'single':
                session['url'] = request.form.get('url')
                return redirect(url_for('single'))

            case 'lista':
                file = request.files.get('textfile')
                filename = secure_filename(file.filename)

                try:
                    os.remove(f"./upload/{os.listdir('./upload')[0]}")
                except:
                    pass
                os.makedirs("./upload", exist_ok=True)
                file.save(os.path.join('upload', filename))

                return redirect(url_for('lista'))
    return render_template("index.html")

@app.route("/convert_lista")
def lista():
    download()
    try:
        os.remove("musics.zip")
    except:
        pass
    shutil.make_archive('musics', 'zip', 'musics')
    return send_from_directory('.', 'musics.zip', as_attachment=True)

@app.route("/convert_single")
def single():
    downloadSingle(session['url'])
    name = os.listdir('musics')[0]
    return send_from_directory('musics', name, as_attachment=True)