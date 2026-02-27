import streamlit as st

tab1, tab2 = st.tabs(['Text Generator', 'Image Generator'])

with tab1:
    input_prompt = st.text_input('Enter the prompt for Text Generator')

    if st.button('Generate Text'):
        st.write(f"Text AI generated: {input_prompt[::-1]}")

with tab2:
    input_prompt = st.text_input('Enter the prompt for Image Generator')

    if st.button('Generate Image'):
        st.image('streamlit.png')

# st.columns(column_count)

col1, col2 = st.columns(2)

with col1:
    st.header('GPT-4 Output')
    st.write('AI says: Hello from GPT4')

with col2:
    st.header('Llama 3 Output')
    st.write('AI says: Hello from Llama 3')