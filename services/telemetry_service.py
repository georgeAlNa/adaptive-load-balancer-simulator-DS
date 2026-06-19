import random
from core.state import get_servers

def run_telemetry():
    """
    Telemetry & Health Monitor service
    """
    servers = get_servers()
    
    for s_name, s_data in servers.items():
        if s_data["is_alive"]:
            # Simulate CPU load
            if random.random() < 0.08:
                s_data["cpu_load"] = random.randint(91, 100)
            else:
                s_data["cpu_load"] = random.randint(10, 85)
                
            # Failure detection (Health Check)
            if s_data["cpu_load"] > 90:
                s_data["is_alive"] = False
                
            # Feedback Loop for adjusting weights
            if s_data["errors"] > 5:
                # Penalize
                s_data["weight"] = max(10, s_data["weight"] - 30)
            else:
                # Reward / Recover
                s_data["weight"] = min(100, s_data["weight"] + 10)
