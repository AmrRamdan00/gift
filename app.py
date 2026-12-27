"""
"My flower" - a sparkling 3D bouquet for Nour, served with Streamlit.

The bouquet geometry is built in Python (scene.py) and rendered live in the
viewer's browser with WebGL (bouquet.html), so it works on Streamlit
Community Cloud, which has no GPU or display.

Run locally:
    pip install -r requirements.txt
    streamlit run app.py

Personalise via the sidebar, or with a link such as:
    https://<your-app>.streamlit.app/?name=Nour&msg=My%20flower
"""

import base64
import json
from pathlib import Path
from urllib.parse import urlencode

import streamlit as st

from scene import build_payload

DEFAULT_NAME = "Nour"
DEFAULT_SUB = "2027 \N{BLACK HEART SUIT} Forever"   # line under the name
DEFAULT_MESSAGE = "My flower"
HERE = Path(__file__).parent
SOUND_FILE = HERE / "sound.mp3"   # background music; the page works without it too

st.set_page_config(
    page_title=f"For {DEFAULT_NAME} \N{ROSE}",
    page_icon="\N{ROSE}",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .block-container { padding-top: 1.2rem; padding-bottom: 1rem; }
      [data-testid="stCaptionContainer"] { text-align: center; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner=False)
def scene_json() -> str:
    """Bouquet geometry, built once per server process."""
    return json.dumps(build_payload(), separators=(",", ":"))


@st.cache_data(show_spinner=False)
def template() -> str:
    return (HERE / "bouquet.html").read_text(encoding="utf-8")


@st.cache_data(show_spinner=False)
def sound_json() -> str:
    """The music as a JSON string holding a data: URL, or null if there's no file."""
    if not SOUND_FILE.exists():
        return "null"
    b64 = base64.b64encode(SOUND_FILE.read_bytes()).decode("ascii")
    return json.dumps(f"data:audio/mpeg;base64,{b64}")


def render_page(name: str, sub: str, message: str) -> str:
    # The text only ever reaches a <canvas> via fillText; escaping "<" keeps it
    # from closing the <script> tag no matter what is typed.
    cfg = json.dumps({"name": name, "sub": sub, "message": message}).replace("<", "\\u003c")
    return (template()
            .replace("__PAYLOAD__", scene_json())
            .replace("__CONFIG__", cfg)
            .replace("__SOUND__", sound_json()))


params = st.query_params
with st.sidebar:
    st.header("Personalise")
    name = st.text_input("Name", params.get("name", DEFAULT_NAME), max_chars=24)
    sub = st.text_input("Line under the name", params.get("sub", DEFAULT_SUB), max_chars=30,
                        help="A \N{BLACK HEART SUIT} or \N{WHITE HEART SUIT} here glows red.")
    message = st.text_input("Message", params.get("msg", DEFAULT_MESSAGE), max_chars=40)
    height = st.slider("Bouquet height (px)", 560, 1200, 780, step=20)
    st.divider()
    st.caption("Shareable link for this text (add it to the end of your app's address):")
    st.code("?" + urlencode({"name": name, "sub": sub, "msg": message}), language=None)

with st.spinner("Arranging the flowers\N{HORIZONTAL ELLIPSIS}"):
    page = render_page(name.strip(), sub.strip(), message.strip())

if hasattr(st, "iframe"):
    st.iframe(page, height=height)
else:  # Streamlit releases before st.iframe existed
    import streamlit.components.v1 as components

    components.html(page, height=height)

st.caption("Drag to rotate \N{MIDDLE DOT} scroll to zoom \N{MIDDLE DOT} "
           "\N{SPEAKER WITH ONE SOUND WAVE} music on/off \N{MIDDLE DOT} "
           "\N{CLOCKWISE OPEN CIRCLE ARROW} replays \N{MIDDLE DOT} \N{BLACK CIRCLE} saves a 15-second video")
