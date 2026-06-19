import streamlit as st
import random
import pandas as pd

# Import from layers (Clean Architecture)
from core.state import init_state, get_servers, get_logs, get_queue, clear_logs, reset_queue
from infrastructure.circuit_breaker import process_request

def main():
    st.set_page_config(page_title="Load Balancer", layout="wide")
    st.title("Load Balancer ")
    st.markdown("A Load Balancing System.")
    
    # Initialize state
    init_state()
    servers = get_servers()
    logs = get_logs()
    queue_count = get_queue()
    
    # Circuit breaker alert
    if queue_count > 0:
        st.warning(f"Circuit Breaker Triggered: There are **{queue_count}** requests in the Queue because all servers are dead.")
    
    st.subheader("State Layer")
    cols = st.columns(3)
    
    for idx, (s_name, s_data) in enumerate(servers.items()):
        with cols[idx]:
            st.markdown(f"### {s_name}")
            
            if s_data["is_alive"]:
                st.success("Is Alive: True")
            else:
                st.error("Is Alive: False")
                
            st.metric("Weight", s_data["weight"])
            st.metric("CPU Load", f"{s_data['cpu_load']}%")
            st.metric("Errors", s_data["errors"])
            
            # Recovery button
            if not s_data["is_alive"]:
                if st.button(f"Recover {s_name}", key=f"recover_{s_name}"):
                    s_data["is_alive"] = True
                    s_data["cpu_load"] = 0
                    s_data["errors"] = 0
                    s_data["weight"] = 100
                    st.rerun()

    st.divider()
    
    st.subheader("Dynamic Routing Layer (Inject Traffic)")
    col_btn1, col_btn2, _ = st.columns([1, 1, 2])
    
    with col_btn1:
        if st.button("Inject 100 Requests", type="primary", width='stretch'):
            with st.spinner("Processing 100 requests..."):
                for _ in range(100):
                    process_request(f"REQ-{random.randint(1000, 9999)}")
            st.rerun()
            
    with col_btn2:
        if st.button("Clear Logs & Queue", width='stretch'):
            clear_logs()
            reset_queue()
            st.rerun()

    st.subheader("Telemetry Output")
    if logs:
        df = pd.DataFrame(logs[-30:][::-1])
        
        def color_status(val):
            if val == "Success":
                return 'color: #28a745; font-weight: bold'
            elif val == "FALLBACK / QUEUE":
                return 'color: #ffc107; font-weight: bold'
            elif val == "Error":
                return 'color: #dc3545; font-weight: bold'
            return ''
            
        st.dataframe(df.style.map(color_status, subset=['Status']), width='stretch', hide_index=True)
    else:
        st.info("No requests currently. Click 'Inject 100 Requests' to start.")

if __name__ == "__main__":
    main()
