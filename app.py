import streamlit as st
from PIL import Image, ImageDraw

st.set_page_config(page_title="YOLO Pothole Annotation Tool", layout="wide")
st.title("YOLO Pothole Annotation Tool")
st.write("Upload an image, adjust the bounding box coordinates, and download normalized YOLO `.txt` labels.")

if "boxes" not in st.session_state:
    st.session_state.boxes = []

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    img = Image.open(uploaded_file).convert("RGB")
    w, h = img.size

    col1, col2 = st.columns([2, 1])

    with col2:
        st.subheader("Bounding Box Controls")
        class_id = st.number_input("Class ID (0 = pothole)", min_value=0, value=0, step=1)
        x_min = st.slider("Left (X min)", 0, w - 10, int(w * 0.25))
        y_min = st.slider("Top (Y min)", 0, h - 10, int(h * 0.25))
        x_max = st.slider("Right (X max)", x_min + 5, w, int(w * 0.75))
        y_max = st.slider("Bottom (Y max)", y_min + 5, h, int(h * 0.75))

        x_center = ((x_min + x_max) / 2) / w
        y_center = ((y_min + y_max) / 2) / h
        box_w = (x_max - x_min) / w
        box_h = (y_max - y_min) / h
        current_label = f"{class_id} {x_center:.6f} {y_center:.6f} {box_w:.6f} {box_h:.6f}"

        if st.button("Add Box to List"):
            st.session_state.boxes.append((current_label, (x_min, y_min, x_max, y_max)))

        if st.button("Clear All Boxes"):
            st.session_state.boxes = []

    preview = img.copy()
    draw = ImageDraw.Draw(preview)
    for _, coords in st.session_state.boxes:
        draw.rectangle(coords, outline="#00C853", width=4)
    draw.rectangle([x_min, y_min, x_max, y_max], outline="#FF4B4B", width=4)

    with col1:
        st.image(preview, caption="Red = Current Box | Green = Saved Boxes", use_container_width=True)

    all_labels = [lbl for lbl, _ in st.session_state.boxes] or [current_label]
    yolo_text = "\n".join(all_labels)

    st.subheader("Generated YOLO Labels")
    st.code(yolo_text, language="text")

    base_name = uploaded_file.name.rsplit(".", 1)[0]
    st.download_button(
        label="Download YOLO .txt",
        data=yolo_text,
        file_name=f"{base_name}.txt",
        mime="text/plain",
    )
