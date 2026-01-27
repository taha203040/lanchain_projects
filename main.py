import lanchain_helper as lch
import streamlit as st

st.title("Pets name genrator")
an_tp = st.sidebar.selectbox('what is your pet',('Cat','dog', 'Cow','parrot'))
if an_tp == 'Cat':
    pcl = st.sidebar.text_area(label='What color is your Cat?',max_chars=13)
if an_tp == 'dog':
    pcl = st.sidebar.text_area(label='What color is your dog ?',max_chars=13)
if an_tp == 'Cow':
    pcl = st.sidebar.text_area(label='What color is your Cow ?',max_chars=13)
# if pcl : 
    # res = lch.gen_name(animal_type=an_tp,petclr=pcl)
    # st.text(res)
