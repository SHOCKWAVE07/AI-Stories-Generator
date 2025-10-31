import streamlit as st
from story_generator import generate_story, narrate_story
from PIL import Image

st.title("AI Stories Generator")
st.markdown("Upload 1 to 10 images, choose a style and let AI write and narrate a story for you!")

with st.sidebar:
    st.header("Controls")
    
    uploaded_files =  st.file_uploader(
        "Upload Images",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )

    story_style = st.selectbox(
        "Choose Story Style",
        options=[
            "Fairy Tale",
            "Science Fiction",
            "Mystery",
            "Adventure",
            "Horror",
            "Comedy"
        ]
    )

    generate_button = st.button("Generate Story and narrate", type="primary")
            

if generate_button:
    if not uploaded_files:
        st.warning("Please upload at least one image to generate a story.")
    elif len(uploaded_files) > 10:
        st.warning("Please upload no more than 10 images.")
    else:
        with st.spinner("Generating story..."):
            try:
                images = [Image.open(uploaded_file) for uploaded_file in uploaded_files]
                st.subheader("Uploaded Images")
                image_cols = st.columns(len(images))

                for col,img in enumerate(images):
                    with image_cols[col]:
                        st.image(img, use_container_width=True)

                response = generate_story(images, story_style)
                if "Error" in response or "failed" in response.lower() or "API key" in response:
                    st.error(response)
                else:
                    st.subheader(f"Your {story_style} Story")
                    st.success(response)

                st.subheader("Narration")
                try:
                    audio_bytes = narrate_story(response)
                    st.audio(audio_bytes, format='audio/mp3')
                except Exception as e:
                    st.error(f"Error generating narration: {e}")

            except Exception as e:
                st.error(f"Error loading images: {e}")


        
        