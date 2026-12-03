from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
from urllib.parse import urlparse
import yt_dlp
import threading, uuid, shutil
app=Flask(__name__, static_folder='static')
ROOT=Path(__file__).resolve().parent
MUSIC=ROOT/'music'; MUSIC.mkdir(exist_ok=True)
jobs={}
@app.get('/')
def home(): return app.send_static_file('index.html')
@app.get('/api/library')
def library(): return jsonify([p.name for p in sorted(MUSIC.glob('*.mp3'))])
@app.get('/music/<path:name>')
def music(name): return send_from_directory(MUSIC,name,as_attachment=request.args.get('download')=='1')
@app.post('/api/convert')
def convert():
    data=request.get_json() or {}; url=data.get('url',''); quality=str(data.get('quality','192'))
    try: parsed=urlparse(url)
    except ValueError: return jsonify(error='Invalid URL'),400
    if parsed.scheme!='https' or parsed.hostname not in ('youtube.com','www.youtube.com','m.youtube.com','youtu.be') or quality not in ('128','192','256','320') or not data.get('authorized'):
        return jsonify(error='Enter a valid YouTube link and confirm authorization.'),400
    if not shutil.which('ffmpeg'): return jsonify(error='FFmpeg is not installed or not on PATH.'),400
    if any(j['state']=='working' for j in jobs.values()): return jsonify(error='A conversion is already running.'),409
    jid=uuid.uuid4().hex; jobs[jid]={'state':'working','progress':0}
    def hook(d):
        if d['status']=='downloading':
            total=d.get('total_bytes') or d.get('total_bytes_estimate') or 0
            if total: jobs[jid]['progress']=min(99,int(d.get('downloaded_bytes',0)*100/total))
    def run():
        try:
            with yt_dlp.YoutubeDL({'format':'bestaudio/best','outtmpl':str(MUSIC/'%(title).150B [%(id)s].%(ext)s'),'noplaylist':True,'windowsfilenames':True,'progress_hooks':[hook],'postprocessors':[{'key':'FFmpegExtractAudio','preferredcodec':'mp3','preferredquality':quality}]}) as y: y.download([url])
            jobs[jid].update(state='done',progress=100)
        except Exception as e: jobs[jid].update(state='error',error=str(e))
    threading.Thread(target=run,daemon=True).start(); return jsonify(id=jid)
@app.get('/api/jobs/<jid>')
def job(jid): return jsonify(jobs.get(jid,{'state':'error','error':'Unknown job'}))
if __name__=='__main__': app.run(host='127.0.0.1',port=8765,threaded=True)
