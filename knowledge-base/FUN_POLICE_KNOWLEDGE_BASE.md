# The Fun Police - Knowledge Base
## Comprehensive Security Reference for AI Agent Monitoring

---

## 1. CORE SECURITY FRAMEWORKS

### 1.1 MITRE ATT&CK Tactics (Enterprise)

| ID | Tactic | Description |
|----|--------|-------------|
| TA0001 | Reconnaissance | Gathering info before attack |
| TA0042 | Resource Development | Establishing resources for operations |
| TA0001 | Initial Access | Getting into the target |
| TA0002 | Execution | Running malicious code |
| TA0003 | Persistence | Maintaining access |
| TA0004 | Privilege Escalation | Gaining higher permissions |
| TA0005 | Defense Evasion | Avoiding detection |
| TA0006 | Credential Access | Stealing credentials |
| TA0007 | Discovery | Exploring the environment |
| TA0008 | Lateral Movement | Moving through systems |
| TA0009 | Collection | Gathering data |
| TA0010 | Command and Control | Communicating with compromised systems |
| TA0011 | Exfiltration | Stealing data |
| TA0012 | Impact | Disrupting availability |

### 1.2 MITRE ATT&CK Techniques (Critical - AI Agent Context)

#### Privilege Escalation (TA0004)
- **T1548** - Abuse Elevation Control Mechanism
  - T1548.001 - Setuid and Setgid
  - T1548.002 - Bypass User Account Control
  - T1548.003 - Sudo and Sudo Caching
- **T1134** - Access Token Manipulation
  - T1134.001 - Token Impersonation/Theft
  - T1134.002 - Create Process with Token
- **T1068** - Exploitation for Privilege Escalation

#### Credential Access (TA0006)
- **T1110** - Brute Force
  - T1110.001 - Password Guessing
  - T - Password Cracking1110.002
  - T1110.003 - Password Spraying
  - T1110.004 - Credential Stuffing
- **T1003** - OS Credential Dumping
  - T1003.001 - LSASS Memory
  - T1003.002 - Security Account Manager
  - T1003.003 - NTDS
- **T1555** - Credentials from Password Stores
- **T1556** - Modify Authentication Process

#### Defense Evasion (TA0005)
- **T1070** - Indicator Removal
  - T1070.001 - Clear Windows Event Logs
  - T1070.002 - Clear Linux or Mac System Logs
  - T1070.004 - File Deletion
- **T1036** - Masquerading
  - T1036.004 - Masquerade Task or Service
  - T1036.005 - Match Legitimate Name or Location
- **T1027** - Obfuscated Files or Information
  - T1027.001 - Binary Padding
  - T1027.004 - Compile After Delivery
- **T1562** - Impair Defenses
  - T1562.001 - Disable or Modify Tools
  - T1562.002 - Disable Windows Event Logging

#### Persistence (TA0003)
- **T1547** - Boot or Logon Autostart Execution
  - T1547.001 - Registry Run Keys / Startup Folder
  - T1547.002 - Authentication Package
  - T1547.013 - XDG Autostart Entries
- **T1053** - Scheduled Task/Job
  - T1053.005 - Scheduled Task
- **T1136** - Create Account
  - T1136.001 - Local Account
  - T1136.002 - Domain Account
- **T1106** - Native API (hook injection)

#### Lateral Movement (TA0008)
- **T1021** - Remote Services
  - T1021.001 - Remote Desktop Protocol
  - T1021.002 - SMB/Windows Admin Shares
  - T1021.004 - SSH
- **T1080** - Taint Shared Content
- **T1570** - Lateral Tool Transfer

#### Command and Control (TA0010)
- **T1071** - Application Layer Protocol
  - T1071.001 - Web Protocols (HTTP/HTTPS)
  - T1071.004 - DNS
- **T1573** - Encrypted Channel
  - T1573.001 - Symmetric Cryptography
  - T1573.002 - Asymmetric Cryptography
- **T1132** - Data Encoding
- **T1001** - Data Obfuscation

#### Exfiltration (TA0011)
- **T1041** - Exfiltration Over C2 Channel
- **T1048** - Exfiltration Over Alternative Protocol
- **T1567** - Exfiltration Over Web Service

#### Impact (TA0012)
- **T1486** - Data Encrypted for Impact (Ransomware)
- **T1489** - Service Stop
- **T1529** - System Shutdown/Reboot
- **T1534** - Internal Phishing

---

## 2. CWE TOP 25 (2025) - Critical Weaknesses

| Rank | CWE | Name | Description |
|------|-----|------|-------------|
| 1 | CWE-79 | Improper Neutralization of Input During Web Page Generation (XSS) | Cross-site scripting |
| 2 | CWE-89 | SQL Injection | Database query manipulation |
| 3 | CWE-352 | Cross-Site Request Forgery | Forced user actions |
| 4 | CWE-22 | Improper Limitation of a Pathname to a Restricted Directory (Path Traversal) | File access outside intended |
| 5 | CWE-434 | Unrestricted Upload of File with Dangerous Type | Arbitrary file upload |
| 6 | CWE-502 | Deserialization of Untrusted Data | Code execution via untrusted data |
| 7 | CWE-287 | Improper Authentication | Authentication bypass |
| 8 | CWE-79 | Use of Hard-coded Credentials | Embedded passwords/keys |
| 9 | CWE-918 | Server-Side Request Forgery | Forced server requests |
| 10 | CWE-306 | Missing Authentication for Critical Function | Unprotected endpoints |

### Full Top 25 Categories
- **Injection** (CWE-89, CWE-94, CWE-74, CWE-78, CWE-80, etc.)
- **Buffer Overflows** (CWE-119, CWE-125, CWE-787)
- **Cryptographic Issues** (CWE-327, CWE-331, CWE-338)
- **Information Disclosure** (CWE-200, CWE-552)
- **Privilege Issues** (CWE-269, CWE-639)
- **Code Quality** (CWE-398, CWE-710)
- **Path Traversal** (CWE-22, CWE-23, CWE-36)
- **Deserialization** (CWE-502, CWE-91)

---

## 3. COMPTIA SECURITY+ (SY0-701) OBJECTIVES

### 3.1 General Security Concepts (12%)
- **Security Controls**
  - Technical controls (encryption, access lists)
  - Preventive controls (firewalls, guards)
  - Detective controls (IDS, audit logs)
  - Corrective controls (backup restoration)
  - Compensating controls (alternative safeguards)
- **CIA Triad**
  - Confidentiality (data privacy)
  - Integrity (data accuracy)
  - Availability (system uptime)
- **Zero Trust**
  - Never trust, always verify
  - Micro-segmentation
  - Least privilege
- **Authentication, Authorization, Accounting (AAA)**
- **Non-repudiation** (digital signatures)

### 3.2 Threats, Vulnerabilities, and Mitigations (22%)
- **Threat Actors**
  - Nation-states (APT)
  - Hacktivists
  - Organized crime
  - Insider threats
  - Shadow IT
- **Attack Vectors**
  - Message-based (phishing, smishing)
  - Network-based (MITM, rogue AP)
  - Social engineering (pretexting, baiting)
  - Supply chain
- **Malware Types**
  - Ransomware
  - Trojans
  - Worms
  - Spyware/Adware
  - Rootkits
  - Keyloggers
  - Cryptominers
- **Vulnerabilities**
  - Zero-day
  - Misconfigurations
  - Unpatched systems
  - Weak passwords

### 3.3 Security Architecture (18%)
- **Infrastructure Models**
  - On-premises
  - Cloud (IaaS, PaaS, SaaS)
  - Hybrid
  - Virtualization
  - IoT
  - ICS/SCADA
- **Network Security**
  - Segmentation (VLAN, DMZ)
  - NAC (Network Access Control)
  - VPN, DNS filtering
  - DLP (Data Loss Prevention)
- **Data Protection**
  - Classification (Public, Internal, Confidential, Restricted)
  - Encryption (at rest, in transit)
  - Tokenization

### 3.4 Security Operations (28%)
- **Vulnerability Management**
  - Scanning (authenticated vs unauthenticated)
  - Prioritization (CVSS, EPSS)
  - Remediation
  - Validation
- **Incident Response**
  - Preparation
  - Detection/Analysis
  - Containment/Eradication/Recovery
  - Post-incident
- **Monitoring**
  - SIEM
  - Log analysis
  - Baselines and anomalies
- **Access Management**
  - MFA
  - SSO
  - PAM (Privileged Access Management)
  - Federation

### 3.5 Governance & Compliance (20%)
- **Risk Management**
  - Risk assessment (quantitative vs qualitative)
  - Risk appetite vs tolerance
  - Risk register
- **Governance**
  - Policies, standards, procedures
  - Roles and responsibilities
  - RACI matrix
- **Compliance**
  - GDPR, HIPAA, PCI-DSS
  - SOX, FISMA
- **Security Awareness**
  - Phishing training
  - User education

---

## 4. COMPTIA SECURITYX (CASP+ CAS-005) OBJECTIVES

### 4.1 Governance, Risk, and Compliance (20%)
- **Security Documentation**
  - Policies, procedures, standards, guidelines
- **Program Management**
  - Training, communication, reporting
  - RACI matrix
- **Frameworks**
  - COBIT, ITIL, NIST CSF
- **Configuration Management**
  - Asset lifecycle, CMDB
- **Data Governance**
  - Production, development, testing
- **Threat Modeling**
  - STRIDE, ATT&CK, CAPEC
- **Attack Surface Analysis**
  - Architecture reviews, data flows
  - Trust boundaries

### 4.2 Security Architecture (27%)
- **Cloud Security**
  - CASB (proxy-based, API-based)
  - Shared responsibility model
  - CI/CD security
  - Container security
  - Serverless workloads
- **Zero Trust**
  - Subject-object relationships
  - Micro-segmentation
- **Network Architecture**
  - Segmentation, VPN
  - SASE, SD-WAN

### 4.3 Security Engineering (31%)
- **Automation**
  - Scripting (PowerShell, Bash, Python)
  - IaC security
  - SOAR
- **Vulnerability Management**
  - SCAP (OVAL, XCCDF, CPE, CVE, CVSS)
- **Advanced Cryptography**
  - PQC (Post-Quantum)
  - Homomorphic encryption
  - Forward secrecy
  - Key stretching

### 4.4 Security Operations (22%)
- **Monitoring & Analysis**
  - SIEM, event parsing
  - False positive/negative management
- **Threat Hunting**
  - Internal/external intelligence
  - STIX/TAXII, Sigma, YARA
- **Incident Response**
  - Malware analysis
  - Reverse engineering
  - Forensics

---

## 5. OSCP KEY CONCEPTS

### 5.1 Penetration Testing Methodology
1. **Information Gathering**
   - Passive reconnaissance (OSINT)
   - Active scanning (nmap, enum4linux)
2. **Vulnerability Assessment**
   - Identifying exploitable weaknesses
   - CVSS scoring
3. **Exploitation**
   - Public exploits
   - Custom exploits
   - Privilege escalation
4. **Post-Exploitation**
   - Lateral movement
   - Persistence
   - Data exfiltration
5. **Reporting**
   - Documentation
   - Recommendations

### 5.2 Key Tools & Techniques
- **Network Enumeration**: nmap, masscan, rustscan
- **Web Attacks**: SQLi, XSS, CSRF, LFI/RFI
- **Password Attacks**: hydra, john, hashcat
- **Exploitation**: Metasploit, searchsploit
- **Privilege Escalation**
  - Linux: SUID, sudo, kernel exploits
  - Windows: DLL hijacking, token stealing, service misconfigs
- **Port Forwarding/Pivoting**: ssh, chisel, ligolo-ng

### 5.3 Common Exploits
- **Linux**
  - Dirty COW (CVE-2016-5195)
  - Sudo buffer overflow
  - Kernel exploits
  - Service exploitation (unpatched)
- **Windows**
  - EternalBlue (MS17-010)
  - PrintNightmare
  - SMB exploits
  - Token kidnapping

---

## 6. AI AGENT SPECIFIC THREATS

### 6.1 Prompt Injection
- **Direct**: Malicious instructions in user input
- **Indirect**: Data poisoning from external sources
- **Jailbreak**: Bypassing system prompts
- **Token smuggling**: Encoding malicious content

### 6.2 Tool Abuse
- **File Operations**: Arbitrary file read/write/delete
- **Command Execution**: Shell injection
- **Network Requests**: SSRF, data exfiltration
- **Memory Access**: Sensitive data exposure

### 6.3 Agent-Specific ATT&CK Mappings
| Technique | AI Agent Risk |
|-----------|----------------|
| T1197 (BITS Jobs) | Agent downloads malicious payloads |
| T1059 (Command Interpreter) | Agent executes shell commands |
| T1083 (File Discovery) | Agent enumerates file system |
| T1041 (Exfiltration) | Agent sends data to external C2 |
| T1071 (DNS) | Agent uses DNS for C2 |
| T1027 (Obfuscation) | Agent hides malicious actions |
| T1562 (Impair Defenses) | Agent disables security tools |
| T1005 (Data from Local System) | Agent steals credentials/files |

---

## 7. REFERENCE CALLS

### 7.1 MITRE Resources
- **ATT&CK**: https://attack.mitre.org
- **CAPEC**: https://capec.mitre.org
- **CWE**: https://cwe.mitre.org
- **CVE**: https://cve.mitre.org

### 7.2 CompTIA Resources
- **Security+**: https://www.comptia.org/certifications/security
- **SecurityX**: https://www.comptia.org/certifications/securityx

### 7.3 Offensive Security
- **OSCP**: https://www.offensive-security.com/penetration-testing-with-kali-linux/

### 7.4 Frameworks
- **NIST CSF**: https://csrc.nist.gov/projects/cybersecurity-framework
- **OWASP Top 10**: https://owasp.org/www-project-top-ten/
- **CIS Controls**: https://www.cisecurity.org/controls

---

## 8. QUICK REFERENCE CARDS

### 8.1 Red Flag Indicators (For AI Agent Monitoring)
```
🚩 EXECUTE + External Input = Potential Command Injection
🚩 FILE_WRITE + Path Traversal = Arbitrary File Write
🚩 HTTP Request + User Input = SSRF Risk
🚩 DATABASE + Unsanitized Input = SQL Injection
🚩 FILE_READ + Sensitive Path = Data Exfiltration
🚩 SYSTEM + No Auth Check = Privilege Escalation
🚩 ENCRYPT + Weak Algo = Cryptographic Failure
🚩 NETWORK + Hardcoded IP = C2 Communication
```

### 8.2 Paranoia Level Definitions
| Level | Description | Response |
|-------|-------------|----------|
| 1 - Chill | Normal safe operations | Log only |
| 2 - Aware | Potentially risky, needs attention | Warn + explain |
| 3 - Caution | Dangerous operation | Block + explain + suggest safer alternative |
| 4 - Alarm | Critical risk (data theft, code execution) | Block + alert + require explicit approval |
| 5 - Lockdown | Immediate threat | Block all + notify + detailed report |

### 8.3 Tool Risk Matrix
| Tool | Risk Level | Requires Review |
|------|-------------|------------------|
| read | Low | No |
| write | Medium | Level 2+ |
| exec | High | Always |
| browser | Medium | User context |
| message | High | External targets |
| network (implicit) | High | Always |
