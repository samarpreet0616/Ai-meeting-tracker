import streamlit as st
import tempfile
import os

from transcriber import transcribe_audio
from summarizer import summarize_meeting


st.set_page_config(
    page_title="AI Meeting Assistant",
    layout="wide"
)

st.title("AI Meeting Assistant")
st.write("Upload meeting audio and generate transcript + meeting notes.")

uploaded_file = st.file_uploader(
    "Upload audio file",
    type=["mp3", "wav", "m4a"]
)

if uploaded_file is not None:

    st.audio(uploaded_file)

    if st.button("Process Meeting"):

        file_extension = os.path.splitext(uploaded_file.name)[1]

        with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=file_extension
        ) as temp_file:

            temp_file.write(uploaded_file.read())
            temp_audio_path = temp_file.name

        try:

            with st.spinner("Transcribing audio..."):
                transcript = transcribe_audio(temp_audio_path)

            st.subheader("Transcript")
            st.write(transcript)

            with st.spinner("Generating meeting notes..."):
                summary = summarize_meeting(transcript)

            st.subheader("Meeting Notes")
            st.write(summary)

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                st.error(
                    "Gemini is currently overloaded. Please try again in a few minutes."
                )

            else:

                st.error(
                    "Something went wrong while processing the meeting."
                )

                st.exception(e)

        finally:

            if os.path.exists(temp_audio_path):
                os.remove(temp_audio_path)
