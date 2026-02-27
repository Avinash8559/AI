# core output components of streamlit like json, image, button, spinner, sidebar

import streamlit as st
from PIL import Image
import time

# JSON - Javascript Object Notation
model_output = {
    "firstName": "Manoj",
    "lastName": "Krishnan",
    "email": "manoj.krishnan@example.com",
    "mobile": "9876543210",
    "password": "Manoj@123"
}

model_output2 = [
  {
    "firstName": "Manoj",
    "lastName": "Krishnan",
    "email": "manoj.krishnan@example.com",
    "mobile": "9876543210",
    "password": "Manoj@123"
  },
  {
    "firstName": "Anitha",
    "lastName": "Reddy",
    "email": "anitha.reddy@example.com",
    "mobile": "9123456780",
    "password": "Ani@456"
  },
  {
    "firstName": "Karthik",
    "lastName": "Subramanian",
    "email": "karthik.subramanian@example.com",
    "mobile": "9098765432",
    "password": "Karthik@789"
  },
  {
    "firstName": "Asha",
    "lastName": "Nair",
    "email": "asha.nair@example.com",
    "mobile": "9445566778",
    "password": "Asha#2024"
  }
]

st.json(model_output2)



from pathlib import Path
# Get the folder where this script is located
BASE_DIR = Path(__file__).parent

# Construct full path to the image
image_path = BASE_DIR / "images" / "streamlit.png"

# Check if image exists
if image_path.exists():
    image = Image.open(image_path)
    st.image(image)
else:
    st.error("Image not found. Check filename and folder.")




# Buttons - Action will be triggered on click of button. (Function will be called onclick of button)
prompt = st.text_area('Enter text to summarize: ')

if st.button('Generate Summary'):
    summary = f"Summary: {prompt[:50]}..."
    st.write(summary)
input_str = "It is a long established fact that a reader will be distracted by the readable content of a page when looking at its layout. The point of using Lorem Ipsum is that it has a more-or-less normal distribution of letters, as opposed to using 'Content here, content here', making it look like readable English. Many desktop publishing packages and web page editors now use Lorem Ipsum as their default model text, and a search for 'lorem ipsum' will uncover many web sites still in their infancy. Various versions have evolved over the years, sometimes by accident, sometimes on purpose (injected humour and the like)."
st.download_button(
    label='Download Summary as Text',
    data=input_str,
    file_name='summary.txt',
    mime='text/plain'
)





# Spinner() - Loading indicator
st.title('Text Generation')
prompt = st.text_input('Enter a prompt: ')

if st.button('Generate'):
    with st.spinner('Generating response...'):
        time.sleep(3)
        st.toast('Generated response successfully')
        st.write(f'AI response for: {prompt}')




# Step by step workflow
st.title('Multi Step workflow')
steps = ['Retrieving documents', 'Summarizing content', 'Generating final answer']

for step in steps:
    st.status(f"{step}...")
    time.sleep(2)
st.success('Agent workflow is completed!')




# Sidebar - Model Settings - Image Generator
st.title('Image Generator')
model_choice = st.sidebar.selectbox('Choose Model: ', ['Model 1', 'Model 2', 'Model 3'])
num_of_images = st.sidebar.slider('No of images: ', 1, 5, 3)
prompt_sidebar = st.sidebar.text_input('Enter a prompt: ', key='sidebar_prompt')
status = st.sidebar.button('Generate', key='generate_images_btn')