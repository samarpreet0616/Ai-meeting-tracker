# AI Meeting Assistant

AI Meeting Assistant is an AI-powered application designed to automate meeting documentation by converting raw meeting audio into structured insights. The application allows users to upload audio recordings, automatically transcribes speech into text using OpenAI Whisper, and generates meaningful meeting notes using Google's Gemini AI.

The goal of this project is to reduce manual note-taking and improve productivity by transforming long conversations into concise, actionable information.

## Features

* Upload meeting audio files through a simple interface
* Speech-to-text transcription using Whisper
* AI-generated meeting summaries using Gemini
* Extraction of key discussion points
* Identification of action items and decisions made
* Streamlit-based interactive UI
* Secure API key management using environment variables

## Tech Stack

* Python
* Streamlit
* Whisper (Speech Recognition)
* Gemini API
* FFmpeg
* dotenv

## Workflow

Audio Upload → Speech Transcription → Transcript Processing → AI Summary Generation → Structured Meeting Insights

## Current Status

Version 1 (MVP) completed with end-to-end functionality including transcription and summarization. Future versions will focus on database integration, meeting history, exports, authentication, and deployment.
