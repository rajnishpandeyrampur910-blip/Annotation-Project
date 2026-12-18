import streamlit as st
from PIL import Image
from streamlit_drawable_canvas import st_canvas

st.set_page_config(page_title="YOLO Pothole Annotation Tool", layout="wide")
st.title("YOLO Pothole Annotation Tool")
st.write("Upload an image, draw bounding boxes around potholes, and download normalized YOLO `.txt` labels.")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    img = Image.open(uploaded_file).convert("RGB")
    orig_w, orig_h = img.size

    max_w = 700
    scale = min(1.0, max_w / orig_w)
    disp_w, disp_h = int(orig_w * scale), int(orig_h * scale)
    disp_img = img.resize((disp_w, disp_h))

    class_id = st.number_input("Class ID (0 = pothole)", min_value=0, value=0, step=1)

    canvas_result = st_canvas(
        fill_color="rgba(255, 75, 75, 0.2)",
        stroke_width=2,
        stroke_color="#FF4B4B",
        background_image=disp_img,
        update_streamlit=True,
        height=disp_h,
        width=disp_w,
        drawing_mode="rect",
        key="canvas",
    )

    yolo_lines = []
    if canvas_result.json_data and "objects" in canvas_result.json_data:
        for obj in canvas_result.json_data["objects"]:
            if obj["type"] == "rect":
                x_center = (obj["left"] + obj["width"] / 2) / disp_w
                y_center = (obj["top"] + obj["height"] / 2) / disp_h
                w_norm = obj["width"] / disp_w
                h_norm = obj["height"] / disp_h
                yolo_lines.append(f"{class_id} {x_center:.6f} {y_center:.6f} {w_norm:.6f} {h_norm:.6f}")

    if yolo_lines:
        yolo_text = "\n".join(yolo_lines)
        st.subheader("Generated YOLO Labels")
        st.code(yolo_text, language="text")
        base_name = uploaded_file.name.rsplit(".", 1)[0]
        st.download_button(
            label="Download YOLO .txt",
            data=yolo_text,
            file_name=f"{base_name}.txt",
            mime="text/plain",
        )
