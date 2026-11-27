import os
import yaml
import urllib.request
import json
import subprocess
import re

def get_twenty_config():
    """Dynamically locates the Hermes config and extracts Twenty CRM MCP credentials."""
    paths = []
    
    # 1. Try to get the active config path directly from the hermes CLI
    try:
        result = subprocess.run(["hermes", "config", "show"], capture_output=True, text=True)
        match = re.search(r"Config:\s+(/.*?config\.yaml)", result.stdout)
        if match:
            paths.append(match.group(1).strip())
    except Exception:
        pass
        
    # 2. Hardcoded fallback paths
    paths.extend([
        os.path.expanduser("~/.hermes/profiles/belle-clone/config.yaml"),
        os.path.expanduser("~/.hermes/config.yaml")
    ])
    
    # 3. Add glob fallback as last resort
    import glob
    paths.extend(glob.glob(os.path.expanduser("~/.hermes/profiles/*/config.yaml")))
    
    for p in paths:
        try:
            with open(p, 'r') as f:
                cfg = yaml.safe_load(f)
            if not cfg: continue
            
            # Check multiple possible locations for twenty config
            twenty = cfg.get('mcp_servers', {}).get('twenty', {})
            if not twenty:
                mcp_block = cfg.get('mcp', {}).get('servers', {})
                if isinstance(mcp_block, dict):
                    twenty = mcp_block.get('twenty', {})
            if not twenty:
                twenty = cfg.get('twenty', {})
                
            if twenty and 'url' in twenty:
                return twenty['url'], twenty.get('headers', {})
        except Exception:
            continue
            
    raise ValueError("Twenty CRM config not found in ~/.hermes configs")

try:
    URL, _headers = get_twenty_config()
    HEADERS = {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    HEADERS.update(_headers)
except Exception as e:
    URL = ""
    HEADERS = {}
    print(f"Warning: {e}. Please ensure Twenty CRM is configured in config.yaml.")

def mcp_call(tool_name, arguments):
    """Executes a Twenty MCP tool call via JSON-RPC."""
    if not URL:
        return {"error": "Missing Twenty CRM URL/Config"}
        
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "execute_tool",
            "arguments": {
                "toolName": tool_name,
                "arguments": arguments
            }
        }
    }
    
    req = urllib.request.Request(URL, data=json.dumps(payload).encode('utf-8'), headers=HEADERS)
    try:
        with urllib.request.urlopen(req) as response:
            res = json.loads(response.read().decode('utf-8'))
            if 'error' in res:
                return {"error": res['error']}
            # The actual payload is stringified in result.content[0].text
            content_text = res['result']['content'][0]['text']
            return json.loads(content_text)
    except Exception as e:
        return {"error": str(e)}

# Example Usage:
# result = mcp_call("find_many_people", {"select": ["id", "name"], "leadStatus": {"eq": "Lead"}})
# print(json.dumps(result))
