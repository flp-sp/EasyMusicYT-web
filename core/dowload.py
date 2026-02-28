import os
import yt_dlp
import ffmpeg
import shutil

def download():
    path = f"./upload/{os.listdir('./upload')[0]}"

    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    url_list = text.splitlines()
    
    ydl_opts = {
        "format" : "bestaudio[ext=m4a]",
        "outtmpl" : "musics/%(title)s.%(ext)s",
    }
    shutil.rmtree("./musics")
    os.makedirs("./musics", exist_ok=True)

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for url in url_list:
            url = url.split("&")[0]
            if "music" in url:
                url = url.replace("music", "www")
            ydl.download([url])

    for musica in os.listdir(path='./musics'):
        musica = musica.replace(".m4a", "")
        ffmpeg.input(f'./musics/{musica}.m4a').output(f'./musics/{musica}.mp3').run()

        os.remove(f'./musics/{musica}.m4a')