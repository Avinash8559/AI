# core input components of streamlit like text_input, text_area, chat_input, file_uploader, selectbox, slider, toggle, checkbox

import select
import streamlit as st


# text_input()
user_prompt = st.text_input('Ask the AI something')
if user_prompt:
    st.write(f"Generating response for {user_prompt}")
    # Call LLM


# text_area()
user_prompt = st.text_area('Write a detailed prompt for text generation: ')

if user_prompt:
    st.write(f"Processing input: {user_prompt}")


# chat_input - session_state
if 'history' not in st.session_state:
    st.session_state.history = []

user_prompt = st.chat_input('Give prompt to Agent: ')

if user_prompt:
    st.session_state.history.append({ 'role' : 'tool', 'content': user_prompt })

for msg in st.session_state.history:
    st.chat_message(msg['role']).write(msg['content'])


# file_uploader
uploaded_file = st.file_uploader('Upload a PDF or image to analyze', type=['pdf', 'png', 'jpg', 'jpeg'])

if uploaded_file:
    st.write(f'Processing file: {uploaded_file.size}')


# selectbox()
selected_model = st.selectbox('Choose a model: ', ['gpt-4o', 'gpt-4o-mini', 'claude-3.5', 'gemini-3.1'])

if selected_model:
    st.write(f"Selected Model: {selected_model}")


# slider()
selected_temp = st.slider('Creativity (temperature)', min_value=0.0, max_value=1.5, value=0.7)

if selected_temp:
    st.write(f'Model temperature: {selected_temp}')


# Toggle 
is_memory_enabled = st.toggle('Enable Agent Memory')

if is_memory_enabled:
    st.write('Memory is turned ON')
else:
    st.write('Memory is turned OFF')

agree = st.checkbox("I agree")

if agree:
    st.write("Great! You agreed!")
