import random
from core.state import get_servers, get_logs, increment_queue
from services.telemetry_service import run_telemetry
from services.routing_service import route_with_health

def process_request(request_id):
    """
    Receive request and manage failures (Circuit Breaker & Fallback)
    """
    # 1. Run telemetry monitor
    run_telemetry()
    
    # 2. Routing
    server_name = route_with_health()
    
    logs = get_logs()
    servers = get_servers()
    
    # 3. Fallback / Circuit Breaker
    if server_name is None:
        increment_queue()
        status = "FALLBACK / QUEUE"
        logs.append({
            "Request ID": request_id,
            "Server": "None",
            "Status": status,
            "Details": "All servers dead. Service Unavailable."
        })
        return status
        
    # 4. Simulate processing on the selected server
    success = random.random() > 0.15
    
    if success:
        servers[server_name]["errors"] = 0
        status = "Success"
    else:
        servers[server_name]["errors"] += 1
        status = "Error"
        
    logs.append({
        "Request ID": request_id,
        "Server": server_name,
        "Status": status,
        "Details": f"Weight: {servers[server_name]['weight']} | Errors: {servers[server_name]['errors']} | CPU: {servers[server_name]['cpu_load']}%"
    })
    
    return status
