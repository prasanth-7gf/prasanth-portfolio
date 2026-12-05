import json
import sys
from pathlib import Path

queue = Path("/store/pizza-outbox.txt")
offline = sys.argv[1] == "offline"
if offline:
    with queue.open("a", encoding="utf-8") as out:
        out.write(json.dumps({"event_id": "branch-1", "oven_c": 210}) + "\n")
    print("Local oven check: OK")
    print("Uplink offline: reading saved in outbox")
else:
    if not queue.exists():
        print("No readings waiting")
    else:
        for record in queue.read_text(encoding="utf-8").splitlines():
            print("Simulated central acknowledgement:", record)
        queue.unlink()
