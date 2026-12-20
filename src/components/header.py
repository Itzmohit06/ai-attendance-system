import streamlit as st

def header_home():
    logo_url = "https://i.ibb.co/tM3TbGrQ/logo.png"
    
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px">
            <img src='{logo_url}' style='height:150px;' />
            <h1 style='text-align:center; color:#E0E3FF'>RollCall<br/>AI</h1>
        </div>   
                
            """, unsafe_allow_html=True)