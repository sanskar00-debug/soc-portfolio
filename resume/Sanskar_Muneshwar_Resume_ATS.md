# Sanskar D. Muneshwar
Maharashtra, India | +91-7058431760 | sanskarmuneshwar2004@gmail.com | linkedin.com/in/sanskar-muneshwar | github.com/sanskar00-debug
Portfolio: https://sanskar00-debug.github.io/soc-portfolio/ | KC7 Cyber: https://kc7cyber.com/profile/Zero-two02 | TryHackMe: https://tryhackme.com/p/zerotw02

---

## EDUCATION
**Sant Gadge Baba Amravati University (SGBAU)** — Amravati, Maharashtra
*B.E., Computer Science and Engineering* — 2022 – 2026
Relevant coursework: Computer Networks, Operating Systems, Database Management Systems, Data Structures & Algorithms

## EXPERIENCE
**IBM SkillsBuild & AICTE** — Remote
*Data Analytics with AI Intern* — Aug 2026 – Sep 2026
- Analyzed multi-table operational datasets in Python and SQL to clean records, identify outliers, and flag irregular patterns
- Applied reproducible validation checks and structured reporting workflows across a 6-week analytics internship

**Foresight Innovations Pvt Ltd** (in support of NCR Atleos) — Part-Time, Concurrent with B.E.
*Customer Support Engineer — Infrastructure Diagnostics & Log Analysis* — Mar 2024 – Jun 2026
- Investigated production incidents and multi-server application logs across 100+ global enterprise accounts under SLA targets
- Queried enterprise Oracle SQL databases to isolate errors, authentication failures, latency spikes, and integrity issues
- Documented reproducible log evidence and incident timelines with engineering and DBA teams for cleaner escalation handoffs

## PROJECTS
**SOAR Playbook Script** | *Python, VirusTotal API, Webhooks, JSON* — github.com/sanskar00-debug/security_soar_playbook_engine
- Enriches flagged IPs via the VirusTotal API (with mock fallback) and routes alerts using an external JSON config file
- Runs a local Windows IP-blocking batch script and posts formatted webhook notifications while keeping keys in `.env`

**Real-Time Log Ingestion Pipeline** | *Python, Apache Kafka, Docker, MongoDB* — github.com/sanskar00-debug/realtime-logstream-ingestion-pipeline
- Normalized mock firewall and auth JSON logs through containerized Kafka (KRaft) into a consistent MongoDB schema
- Added stream-consumer rules flagging brute-force spikes (>=5 failed logins) and high-volume transfers (>400 MB)

**Auth Log Anomaly Clustering** | *Python, Scikit-Learn, K-Means, Pandas* — github.com/sanskar00-debug/security-telemetry-anomaly-engine
- Grouped sample login and transfer sessions using StandardScaler and K-Means clustering to surface unusual outliers
- Exports structured triage rows (`session_id`, `source_ip`, `risk_level`) to `high_risk_security_alerts.csv`

**Cloud Config Audit Script (CSPM)** | *Python, CIS Rules, JSON, Pandas* — github.com/sanskar00-debug/cloud-security-posture-engine
- Audits mock cloud JSON inventories against declarative CIS-inspired rules for storage, open ingress ports, and IAM MFA
- Generates a flat compliance drift CSV listing each failing resource and control domain for quick review

**Network Telemetry Dashboard** | *Tableau Public, NetFlow, Syslog, SQL* — github.com/sanskar00-debug/Cisco-Network-Telemetry-Dashboard
- Visualizes sample syslog and NetFlow data to track packet-drop spikes and device health across firewalls and routers

## TECHNICAL SKILLS
- **Used in Work & Projects:** Oracle SQL, MySQL, Python (pandas, scikit-learn, requests, pymongo), KQL (KC7 Cyber), VirusTotal API, Multi-Server Log Triage, Root-Cause Analysis, SLA Incident Handling, Linux CLI, Apache Kafka (Docker), MongoDB, JSON / REST APIs, Tableau Public, Git
- **Lab Exposure:** Splunk (Intro Lab), Microsoft Sentinel, Wazuh, Wireshark, Nmap, AbuseIPDB, Windows Event Viewer, Burp Suite (Basics)
- **Fundamentals:** TCP/IP, IPv4/IPv6, DNS, HTTP/HTTPS, Routing & Switching, NetFlow/Syslog Concepts, Pyramid of Pain, CIS Control Concepts

## CERTIFICATIONS & HANDS-ON LABS
- **Networking Basics** | Cisco Networking Academy — Nov 2026
- **Data Analytics with AI Internship Program** | IBM & AICTE (ID: IBMACBHDAI0651) — Sep 2026
- **KC7 Cyber — Security Analyst I Path (7/7)** | Global Rank #4,024 · 9,671 pts · 310 investigation questions · 18.5 hrs — Zero-two02
- **TryHackMe — Foundational SOC Labs** | 12 rooms (Intro to SIEM, Win/Linux Threat Detection & Logging) — zerotw02
