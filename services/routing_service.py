import random
from core.state import get_servers

def route_adaptive(healthy_servers):
    """
    Phase 2: Adaptive routing based on current weight (Proportional Random Selection)
    """
    servers = get_servers()
    
    if not healthy_servers:
        return None
        
    total_weight = sum(servers[s]["weight"] for s in healthy_servers)
    
    # Exceptional case if all weights become zero
    if total_weight == 0:
        return random.choice(healthy_servers)
        
    rand_val = random.uniform(0, total_weight)
    cumulative = 0
    for s in healthy_servers:
        cumulative += servers[s]["weight"]
        if rand_val <= cumulative:
            return s

def route_with_health():
    """
    Phase 1: Filter Dead -> Route
    """
    servers = get_servers()
    healthy_servers = [s for s in servers if servers[s]["is_alive"]]
    return route_adaptive(healthy_servers)
