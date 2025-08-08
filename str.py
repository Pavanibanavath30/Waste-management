import streamlit as st
import requests
st.title("🗑️🚮 Waste Management ♻️")
img_byte = None
cam = None
if st.button("Start"):
    
    access_camera = st.checkbox("Access Camera")
    predict_image = st.checkbox("Upload Image")
    if cam:
        img_byte=cam.getvalue()
        st.image(img_byte,caption="bottle")
    if img_byte:
       dic={"file":img_byte}
       res=requests.post("http://127.0.0.1:8000/predict",files=dic)
       response=res.json()
       st.write(response["predicted_type"])


    