import streamlit as st

def main():
    st.title("Resolution Selection App")
    resolutions = ["1080p", "720p", "480p", "360p", "144p"]
    selected_resolution = st.button("Download")
    
    if selected_resolution:
        for resolution in resolutions:
            choose = st.button(f'Download {resolution}')
if __name__ == "__main__":
    main()
