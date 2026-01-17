import streamlit as st
import requests
import time
import os

# Backend API URL
API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="PulsePoint AI",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 PulsePoint AI")
st.markdown("Transform long-form videos into viral shorts instantly.")

uploaded_file = st.file_uploader("Upload a video (MP4)", type=["mp4"])

if uploaded_file is not None:
    if st.button("Process Video"):
        with st.spinner("Uploading video..."):
            try:
                files = {"file": uploaded_file}
                response = requests.post(f"{API_URL}/upload", files=files)
                
                if response.status_code == 200:
                    job_data = response.json()
                    job_id = job_data["job_id"]
                    st.success(f"Video uploaded successfully! Job ID: {job_id}")
                    
                    # Status polling
                    status_placeholder = st.empty()
                    progress_bar = st.progress(0)
                    
                    while True:
                        status_res = requests.get(f"{API_URL}/status/{job_id}")
                        if status_res.status_code == 200:
                            status_data = status_res.json()
                            status = status_data["status"]
                            message = status_data["message"]
                            
                            status_placeholder.info(f"Status: {status} - {message}")
                            
                            if status == "processing":
                                progress_bar.progress(50)
                            elif status == "completed":
                                progress_bar.progress(100)
                                st.success("Processing Complete!")
                                break
                            elif status == "failed":
                                st.error(f"Processing Failed: {message}")
                                break
                        
                        time.sleep(2)
                        
                    # Show Results
                    if status == "completed":
                        st.subheader("Generated Clips")
                        clips = status_data.get("clips", [])
                        
                        cols = st.columns(3)
                        for i, clip in enumerate(clips):
                            clip_url = f"{API_URL}/download/{clip}"
                            with cols[i % 3]:
                                st.video(clip_url)
                                st.caption(f"Clip {i+1}: {clip}")
                                
                                # Fetch file for download button
                                try:
                                    clip_res = requests.get(clip_url)
                                    if clip_res.status_code == 200:
                                        st.download_button(
                                            label="Download Clip",
                                            data=clip_res.content,
                                            file_name=clip,
                                            mime="video/mp4"
                                        )
                                except:
                                    st.error("Download failed")
                
                else:
                    st.error(f"Upload failed: {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to backend. Is it running?")
