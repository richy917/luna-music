Luna Music - Windows setup
1. Extract the ZIP. Open Command Prompt in the extracted luna_music folder.
2. Install Python if needed. Run: py -m pip install -r requirements.txt
3. Install FFmpeg: winget install --id Gyan.FFmpeg -e
   Reopen Command Prompt and verify: ffmpeg -version
4. Run: py app.py
5. Open http://127.0.0.1:8765 on your PC.
6. Install Tailscale on PC and iPhone, sign into the same private tailnet.
7. On PC run: tailscale serve --bg http://127.0.0.1:8765
   Follow any HTTPS setup prompt. Open the HTTPS URL it prints in iPhone Safari.
8. Share > Add to Home Screen. Do not enable Tailscale Funnel. Restrict tailnet access to your own devices; the app has no separate login.
Keep PC awake and Python running. Downloaded MP3 files can be saved in iPhone Files for offline playback; the app library itself requires connectivity. Use only authorized content and permitted download methods. YouTube changes can break extraction. Higher output bitrate cannot improve source quality.
