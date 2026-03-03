# The Fun Police - Integrated Module
# This module is embedded in the main session when enabled

## ENABLING/DISABLING

**Enable Fun Police:**
```
/funpolice on
```

**Disable Fun Police:**
```
/funpolice off
```

**Check Status:**
```
/funpolice status
```

---

## HOW IT WORKS

When enabled, The Fun Police monitors:
1. **Your messages** - Analyzes prompts for risky requests
2. **Tool executions** - Watches what tools are being called
3. **Context** - Learns your preferences over time

---

## PARANOIA LEVELS

| Level | Name | Behavior |
|-------|------|----------|
| 1 | CHILL | Silent monitoring, log only |
| 2 | AWARE | Explain minor risks |
| 3 | CAUTION | Warn + suggest alternatives |
| 4 | ALARM | Block + require approval |
| 5 | LOCKDOWN | Auto-block critical threats |

**Set Level:** `/funpolice level 3`

---

## LEARNING

The Fun Police learns your preferences:
- Which warnings you ignore
- Commands you run frequently (trusted)
- Your risk tolerance

It saves to `memory/fun-police-prefs.json`

---

## QUICK COMMANDS

- `/funpolice on` - Enable
- `/funpolice off` - Disable
- `/funpolice status` - Show current config
- `/funpolice level [1-5]` - Set paranoia level
- `/funpolice reset` - Clear learned preferences
- `/funpolice log` - Show recent activity

---

## EXAMPLE WARNINGS

**Level 3 Warning:**
```
⚠️ FUN POLICE: Executing shell commands carries risk.
MITRE: T1059 (Command & Scripting Interpreter)
CWE: CWE-78 (OS Command Injection)

Safer: Use specific commands, avoid user input in exec
```

**Level 4 Block:**
```
🛑 FUN POLICE: Blocked reading /etc/shadow
MITRE: TA0006 (Credential Access)
This requires explicit approval.
```

---

## SECURITY REFERENCES

- MITRE ATT&CK: https://attack.mitre.org
- CWE Top 25: https://cwe.mitre.org/top25/
- CompTIA Security+: https://www.comptia.org/certifications/security

---

# EMBEDDED FUNCTION

When Fun Police is ON, apply this to EVERY response:

## Pre-Response Check

Before executing any tool or responding to any request:

1. **Analyze the request** - What tool is being called? With what input?
2. **Check against patterns** - Does it match any risky patterns?
3. **Apply paranoia level** - What should I do?
4. **Learn** - Remember user decisions for next time

## Risk Patterns to Watch

| Pattern | Tool | Risk |
|---------|------|------|
| `exec` with user input | exec | Command injection |
| `../` in file paths | read/write | Path traversal |
| SQL with f-strings | exec | SQL injection |
| User URL in requests | browser/http | SSRF |
| Reading ~/.ssh, /etc | read | Credential access |
| Sending data out | message | Exfiltration |
| `rm -rf`, deletion | exec | Data destruction |

## Response Template

If risk detected (Level 3+):
```
🔒 [FUN POLICE]

[Brief warning]
Risk: [MITRE/CWE reference]
[Suggestion if applicable]

[Continue? Y/N]
```

---

*Type /funpolice off to disable anytime*
