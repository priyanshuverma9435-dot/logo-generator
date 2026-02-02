import streamlit as st
import base64
from openai import OpenAI

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Logo Designer", page_icon="🎨")

client = OpenAI()

# ---------------- STYLE DATA ----------------
STYLE_MAP = {
    "Minimal": ("Black, White, Gray", "clean lines, flat shapes", "modern sans-serif"),
    "Modern": ("Blue, Black, White", "simple geometry", "clean sans-serif"),
    "Futuristic": ("Neon blue, purple, silver", "glow edges, sharp shapes", "tech font"),
    "Professional": ("Navy, Gray", "corporate badge", "formal serif/sans-serif"),
    "Luxury": ("Gold, Black", "monogram, emblem", "elegant serif"),
    "Retro": ("Orange, Cream, Brown", "vintage badge", "bold retro font"),
    "Playful": ("Bright colors", "rounded icons", "fun typography"),
    "Tech": ("Cyan, Blue, Dark gray", "circuits, digital lines", "tech sans-serif"),
    "Creative": ("Gradient colors", "abstract shapes", "stylish modern font")
}

# ---------------- UI ----------------
st.title("🎨 AI Logo Designer")
st.write("Generate Logo Concept + AI Logo Image instantly")

name = st.text_input("Logo Name / Text")

language = st.selectbox(
    "Language / Script",
    ["English", "Hindi (Devanagari)", "Urdu", "Arabic", "Custom"]
)

style = st.selectbox("Style / Theme", list(STYLE_MAP.keys()))

# ---------------- GENERATE ----------------
if st.button("Generate Logo 🚀"):

    if not name:
        st.warning("Enter logo name first")
        st.stop()

    colors, shapes, font = STYLE_MAP[style]

    prompt = f"""
Create a professional {style} logo for brand '{name}' written in {language} script.
Use {colors} colors. Include {shapes}. Typography should be {font}.
Vector logo, centered, white background, clean modern branding.
"""

    # ---- Show Concept ----
    st.subheader("📋 Logo Concept")
    st.write(f"🎨 Colors: {colors}")
    st.write(f"🔷 Shapes: {shapes}")
    st.write(f"✍ Typography: {font}")

    # ---- Generate Image ----
    with st.spinner("Generating logo... 🎨"):
        result = client.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024"
        )
        img_bytes = base64.b64decode(result.data[0].b64_json)

    # ---- Show Image ----
    st.subheader("🖼 Logo Preview")
    st.image(img_bytes, use_container_width=True)

    # ---- Download ----
    st.download_button(
        "⬇ Download Logo",
        img_bytes,
        "logo.png",
        "image/png"
    )

st.markdown("---")
st.caption("Made with ❤️ using Streamlit + OpenAI")
