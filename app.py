from pathlib import Path
import streamlit as st
from PIL import Image

st.set_page_config(page_title="ASR STOCK EXCHANGE", page_icon="🎉", layout="centered")

APP_DIR = Path(__file__).parent

PHOTO1 = APP_DIR / "img1.jpeg"   # Reveal image
img2_candidates = list(APP_DIR.glob("img2.*"))  # img2 with any extension
PHOTO2 = img2_candidates[0] if img2_candidates else None


# ---------- Page State ----------
if "page" not in st.session_state:
    st.session_state.page = 1


# =====================================================
# PAGE 1 — TEXT + CENTER BUTTON + CENTER IMG2
# =====================================================
if st.session_state.page == 1:

    st.title("🎉 CONGRATULATIONS, YOU HAVE WON IPHONE 17 PRO MAX!!!")
    st.write("CLICK HERE TO CLAIM IT ✨")

    # ⭐ TRUE CENTER BUTTON (5 columns)
    c1, c2, c3, c4, c5 = st.columns([1, 1, 2, 1, 1])
    with c3:
        if st.button("Click to reveal", use_container_width=True):
            st.session_state.page = 2
            st.rerun()

    st.write("")

    # ⭐ CENTER img2
    if PHOTO2:
        c1, c2, c3, c4, c5 = st.columns([1, 1, 2, 1, 1])
        with c3:
            st.image(str(PHOTO2), use_container_width=True)
    else:
        st.caption("Add img2.png/jpg/etc next to app.py to show it here.")


# =====================================================
# PAGE 2 — HALF SIZE CENTER IMAGE + TEXT
# =====================================================
else:

    if PHOTO1.exists():

        # ⭐ OPEN IMAGE FIRST (fixes NameError)
        img = Image.open(PHOTO1)

        # ⭐ Resize to HALF size
        new_size = (img.width // 2, img.height // 2)
        img = img.resize(new_size)

        # ⭐ CENTER image
        c1, c2, c3, c4, c5 = st.columns([1, 1, 2, 1, 1])
        with c3:
            st.image(img)

        st.markdown(
            "<h2 style='text-align:center;'>😄 Smile, you have been pranked!</h2>",
            unsafe_allow_html=True,
        )

    else:
        st.error("img1.jpeg not found next to app.py")
        st.write("Expected location:", PHOTO1)