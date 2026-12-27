# My flower — a sparkling 3D bouquet for Nour

A glowing, rotatable 3D rose bouquet that writes **"Nour"** above it and
**"My flower"** below it in sparkling script, served as a Streamlit app.

- Drag to rotate, scroll to zoom
- Music (`sound.mp3`) plays in a loop. Browsers only allow sound after a tap, so if
  it can't start by itself it begins on the first tap, click or drag. 🔊 / **M** turns it on or off
- ↻ replays the animation and restarts the song (or press **R**)
- ● records a 15-second video with the music and downloads it (MP4 in Chrome/Edge/Safari, WebM in Firefox)
- The sidebar (») changes the name and message. You can also set them in the link:
  `?name=Nour&msg=My%20flower`

## Files

| File | What it does |
| --- | --- |
| `app.py` | The Streamlit page |
| `scene.py` | Builds the bouquet geometry with numpy |
| `bouquet.html` | WebGL renderer that runs in the visitor's browser |
| `sound.mp3` | Background music (replace it with another MP3 of the same name to change the song) |
| `requirements.txt` | Python packages for Streamlit Cloud |
| `.streamlit/config.toml` | Dark theme |

## Run on your computer

```
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

## Put it online (Streamlit Community Cloud, free)

1. Create a new **public** repository on GitHub, for example `for-nour`.
2. Upload every file in this folder, including the `.streamlit` folder.
   You can drag the files onto the repo page with "Add file → Upload files".
3. Go to <https://share.streamlit.io>, sign in with GitHub and click **Create app**.
4. Pick your repository, branch `main`, and main file `app.py`.
   Under "App URL" choose a name such as `for-nour`.
5. Click **Deploy**. After a minute or two the app is live at
   `https://for-nour.streamlit.app`, ready to send to Nour.
