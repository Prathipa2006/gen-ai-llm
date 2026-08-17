import streamlit as st 
from transformers import pipeline
#page setting
st.set_page_config(page_title="ai text generator",page_icon="🤖")
#title
st.title("ai text generator")
st.write("enter a sentence and let ai complete it")
#load model
@st.cache_resource
def load_model():
    return pipeline("text-generation",
                    model="zai-org/GLM-5.2")
generator=load_model()
#user input
prompt=st.text_area("enter your text:",placeholder="ai is...")
#generation button
if st.button("generate text"):
    if prompt:
        with st.spinner("generating..."):
            result=generator(prompt,max_new_tokens=50,num_return_sequences=1)
            generated_text=result[0],["generated_text"]
            st.subheader("generated text")
            st.write(generated_text)
    else:
        st.warning("please enter something first")


