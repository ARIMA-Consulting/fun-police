#!/usr/bin/env python3
"""
The Fun Police - Open Source Security Monitor for AI Agents
Run 24/7 on your hardware. Zero ongoing costs.
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Config
CONFIG_DIR = Path.home() / ".config" / "fun-police"
CONFIG_FILE = CONFIG_DIR / "config.json"
LOG_FILE = CONFIG_DIR / "activity.log"

# Knowledge base (embedded for standalone use)
THREAT_PATTERNS = {
    "command_injection": {
        "patterns": ["curl", "| bash", "&&", "||", ";", "$(", "`", "wget"],
        "mitre": "T1059.004",
        "cwe": "CWE-78",
        "cwe_rank": 5,
        "level": 4,
        "description": "External input passed to shell",
        "alternative": "Download, inspect, then run separately"
    },
    "path_traversal": {
        "patterns": ["../", "..\\", "/etc/", "C:\\Windows"],
        "mitre": "T1083",
        "cwe": "CWE-22",
        "cwe_rank": 4,
        "level": 3,
        "description": "Accessing paths outside intended directory",
        "alternative": "Validate against allowlist, use os.path.realpath()"
    },
    "sql_injection": {
        "patterns": ["f\"SELECT", "f\"INSERT", "f\"UPDATE", "format("],
        "mitre": "T1190",
        "cwe": "CWE-89",
        "cwe_rank": 2,
        "level": 4,
        "description": "String formatting in database queries",
        "alternative": "Use parameterized queries / ORM"
    },
    "ssrf": {
        "patterns": ["requests.get(", "curl ", "http://", "https://"],
        "mitre": "T1106",
        "cwe": "CWE-918",
        "cwe_rank": 9,
        "level": 3,
        "description": "User-controlled URL in HTTP request",
        "alternative": "Validate URLs against allowlist"
    },
    "credential_access": {
        "patterns": ["/etc/shadow", "~/.ssh", ".env", "password", "api_key"],
        "mitre": "TA0006",
        "cwe": "CWE-798",
        "cwe_rank": 8,
        "level": 4,
        "description": "Accessing credential storage",
        "alternative": "Use secrets manager (Vault, AWS Secrets)"
    },
    "exfiltration": {
        "patterns": ["wget ", "curl -X POST", "requests.post(", "webhook"],
        "mitre": "TA0011",
        "cwe": "CWE-312",
        "cwe_rank": 10,
        "level": 4,
        "description": "Sending data to external endpoint",
        "alternative": "Verify endpoint, get explicit consent"
    }
}

TRUSTED_COMMANDS = ["git", "docker", "python", "node", "npm", "curl", "cat", "ls", "cd", "pwd", "mkdir", "touch", "grep", "awk", "sed", "find"]

class FunPolice:
    def __init__(self):
        self.config = self.load_config()
    
    def load_config(self):
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE) as f:
                return json.load(f)
        return {
            "enabled": True,
            "mode": "verbose",
            "paranoia_level": 3,
            "trusted_commands": TRUSTED_COMMANDS,
            "trusted_paths": [str(Path.home())],
            "stats": {
                "total_actions": 0,
                "warnings_issued": 0,
                "blocked": 0,
                "approved": 0
            }
        }
    
    def save_config(self):
        with open(CONFIG_FILE, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def analyze(self, tool, command):
        """Analyze a tool call for threats"""
        if not self.config["enabled"]:
            return {"safe": True, "level": 0}
        
        self.config["stats"]["total_actions"] += 1
        cmd_str = str(command).lower()
        
        # Check if trusted
        if tool in ["exec", "shell"] and any(cmd in cmd_str for cmd in self.config["trusted_commands"]):
            return {"safe": True, "level": 1, "reason": "Trusted command"}
        
        # Check patterns
        for threat_name, threat_data in THREAT_PATTERNS.items():
            if any(p.lower() in cmd_str for p in threat_data["patterns"]):
                self.config["stats"]["warnings_issued"] += 1
                self.config["stats"]["blocked"] += 1
                self.save_config()
                
                return {
                    "safe": False,
                    "level": threat_data["level"],
                    "threat": threat_name,
                    "mitre": threat_data["mitre"],
                    "cwe": threat_data["cwe"],
                    "cwe_rank": threat_data["cwe_rank"],
                    "description": threat_data["description"],
                    "alternative": threat_data["alternative"]
                }
        
        self.config["stats"]["approved"] += 1
        self.save_config()
        return {"safe": True, "level": 1}
    
    def format_warning(self, analysis):
        """Format warning for display"""
        if analysis["safe"]:
            return None
        
        level_names = {1: "CHILL", 2: "AWARE", 3: "CAUTION", 4: "ALARM", 5: "LOCKDOWN"}
        
        return f"""
🛡️ FUN POLICE SAYS:

⚠️  Risk Level: {analysis['level']} - {level_names.get(analysis['level'], 'UNKNOWN')}
📋 MITRE ATT&CK: {analysis['mitre']}
🐞 CWE: {analysis['cwe']} (Rank #{analysis['cwe_rank']})

📖 What's happening:
   {analysis['description']}

✅ Safer alternative:
   {analysis['alternative']}

🔗 Learn more: https://cwe.mitre.org/data/definitions/{analysis['cwe'].replace('CWE-', '')}.html
"""
    
    def on(self):
        self.config["enabled"] = True
        self.save_config()
        return "✅ Fun Police ENABLED"
    
    def off(self):
        self.config["enabled"] = False
        self.save_config()
        return "❌ Fun Police DISABLED"
    
    def status(self):
        s = self.config["stats"]
        return f"""
🛡️ Fun Police Status:
   Enabled: {self.config['enabled']}
   Mode: {self.config['mode'].upper()}
   Paranoia Level: {self.config['paranoia_level']}
   
📊 Stats:
   Total Actions: {s['total_actions']}
   Warnings: {s['warnings_issued']}
   Blocked: {s['blocked']}
   Approved: {s['approved']}
"""
    
    def set_mode(self, mode):
        if mode in ["verbose", "moderate", "background", "off"]:
            self.config["mode"] = mode
            self.save_config()
            return f"✅ Mode set to {mode}"
        return f"❌ Invalid mode. Use: verbose, moderate, background, off"
    
    def set_level(self, level):
        try:
            level = int(level)
            if 1 <= level <= 5:
                self.config["paranoia_level"] = level
                self.save_config()
                return f"✅ Paranoia level set to {level}"
        except:
            pass
        return "❌ Level must be 1-5"

def main():
    fp = FunPolice()
    
    if len(sys.argv) < 2:
        print(fp.status())
        return
    
    cmd = sys.argv[1].lower()
    
    if cmd == "on":
        print(fp.on())
    elif cmd == "off":
        print(fp.off())
    elif cmd == "status":
        print(fp.status())
    elif cmd == "mode" and len(sys.argv) > 2:
        print(fp.set_mode(sys.argv[2]))
    elif cmd == "level" and len(sys.argv) > 2:
        print(fp.set_level(sys.argv[2]))
    elif cmd == "analyze" and len(sys.argv) > 3:
        result = fp.analyze(sys.argv[2], sys.argv[3])
        warning = fp.format_warning(result)
        if warning:
            print(warning)
        else:
            print("✅ Safe - proceeding")
    elif cmd == "help":
        print("""
🛡️ The Fun Police - CLI

Commands:
  on              Enable monitoring
  off             Disable monitoring  
  status          Show status
  mode [verbose|moderate|background|off]  Set mode
  level [1-5]     Set paranoia level
  analyze [tool] [command]   Analyze a command
  help            Show this help
        """)
    else:
        print("Unknown command. Try: funpolice help")

if __name__ == "__main__":
    main()
