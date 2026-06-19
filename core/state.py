import streamlit as st

def init_state():
    """Initialize the application state in the Session State"""
    if 'servers' not in st.session_state:
        st.session_state.servers = {
            "Server A": {"weight": 100, "errors": 0, "is_alive": True, "cpu_load": 0},
            "Server B": {"weight": 100, "errors": 0, "is_alive": True, "cpu_load": 0},
            "Server C": {"weight": 100, "errors": 0, "is_alive": True, "cpu_load": 0}
        }
    if 'logs' not in st.session_state:
        st.session_state.logs = []
    if 'queue' not in st.session_state:
        st.session_state.queue = 0

def get_servers():
    return st.session_state.servers

def get_logs():
    return st.session_state.logs

def get_queue():
    return st.session_state.queue

def increment_queue():
    st.session_state.queue += 1

def reset_queue():
    st.session_state.queue = 0

def clear_logs():
    st.session_state.logs.clear()
