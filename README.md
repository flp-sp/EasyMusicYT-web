# EasyMusicYT Web

Versão web do projeto EasyMusicYT:
https://github.com/flp-sp/EasyMusicYT

Aplicação desenvolvida com Flask, utilizando yt-dlp e ffmpeg-python.
O sistema permite baixar músicas do YouTube em formato MP3 através de uma interface web simples.

------------------------------------------------------------

FUNCIONALIDADES

- Download de uma única música via link direto
- Download de múltiplas músicas via arquivo .txt
- Conversão automática para MP3
- Interface web simples
- Processamento automático usando yt-dlp + ffmpeg

------------------------------------------------------------

TECNOLOGIAS UTILIZADAS

- Flask
- yt-dlp
- ffmpeg-python
- FFmpeg (instalado no sistema)

------------------------------------------------------------

INSTALAÇÃO

1) Clone o repositório

git clone https://github.com/flp-sp/EasyMusicYT-Web.git
cd EasyMusicYT-Web

2) Crie e ative um ambiente virtual (recomendado)

3) Instale as dependências

pip install -r requirements.txt

4) Instale o FFmpeg (caso não tenha)

Ubuntu/Debian:
sudo apt install ffmpeg

Fedora:
sudo dnf install ffmpeg

Windows:
Baixe em https://ffmpeg.org/download.html

------------------------------------------------------------

COMO EXECUTAR

python ezmusic.py

Acesse no navegador:
http://0.0.0.0:8802

------------------------------------------------------------

COMO USAR

Baixar uma música:
1) Cole o link do YouTube no campo indicado
2) Clique em baixar
3) O arquivo MP3 será gerado automaticamente

Baixar várias músicas:
1) Crie um arquivo .txt
2) Insira os links do YouTube separados por quebra de linha
3) Faça upload do arquivo
4) O sistema irá baixar e converter todas as músicas

------------------------------------------------------------

AVISO

Este projeto é destinado apenas para fins educacionais.
Respeite os direitos autorais e os termos de uso do YouTube.

------------------------------------------------------------

LICENÇA

MIT License