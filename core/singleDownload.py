import os
import yt_dlp
import ffmpeg
import shutil

def downloadSingle(url):
    ydl_opts = {
        "format" : "bestaudio[ext=m4a]",
        "outtmpl" : "musics/%(title)s.%(ext)s",
    }

    shutil.rmtree("./musics")
    os.makedirs("./musics", exist_ok=True)

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        url = url.split("&")[0]
        if "music" in url:
            url = url.replace("music", "www")
        ydl.download(url)

    for musica in os.listdir(path='./musics'):
        musica = musica.replace(".m4a", "")
        ffmpeg.input(f'./musics/{musica}.m4a').output(f'./musics/{musica}.mp3').run()

        os.remove(f'./musics/{musica}.m4a')