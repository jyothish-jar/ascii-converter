import streamlit as st
from PIL import Image

# 1. Configuration
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def resize_image(image, new_width=100):
    width, height = image.size
    ratio = height / width / 1.65  # 1.65 corrects for the height of lines in a browser
    new_height = int(new_width * ratio)
    resized_image = image.resize((new_width, new_height))
    return resized_image

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image):
    pixels = image.getdata()
    characters = "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])
    return characters

def convert_image_to_ascii(image, new_width=100):
    new_image_data = pixels_to_ascii(grayify(resize_image(image, new_width)))
    
    pixel_count = len(new_image_data)
    ascii_image = "\n".join(new_image_data[i:(i+new_width)] for i in range(0, pixel_count, new_width))
    return ascii_image

# 2. The Website Layout
st.set_page_config(page_title="ASCII Art Converter", layout="centered")
st.title("🖼️ Image to ASCII Art")

# Sidebar controls
st.sidebar.header("Settings")
new_width = st.sidebar.slider("Resolution (Width)", 50, 300, 100)
invert = st.sidebar.checkbox("Invert Colors (Dark Mode)", value=True)

if invert:
    ASCII_CHARS = ASCII_CHARS[::-1]

# File Uploader
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    
    # Display original image
    st.image(image, caption="Original Image", use_column_width=True)
    
    # Generate ASCII
    ascii_art = convert_image_to_ascii(image, new_width)
    
    # Display Result
    st.subheader("ASCII Result:")
    st.code(ascii_art, language=None) # .code block ensures monospace font
    
    # Download Button
    st.download_button(
        label="Download ASCII Art",
        data=ascii_art,
        file_name="ascii_art.txt",
        mime="text/plain"
    )