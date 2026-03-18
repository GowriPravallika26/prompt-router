# logger.py

import json
from datetime import datetime


def log_route(intent, confidence, user_message, final_response):

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "intent": intent,
        "confidence": confidence,
        "user_message": user_message,
        "final_response": final_response
    }

    with open("route_log.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry) + "\n")