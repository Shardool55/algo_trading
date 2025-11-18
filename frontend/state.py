import streamlit as st

def get_state():
    if 'dataset_id' not in st.session_state:
        st.session_state['dataset_id'] = None
    return st.session_state
