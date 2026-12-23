# Sanskar D. Muneshwar
**Junior / L1 SOC Analyst | Log Analysis & Incident Triage**
Maharashtra, India | +91-7058431760 | sanskarmuneshwar2004@gmail.com
Portfolio: https://sanskar00-debug.github.io/soc-portfolio/ | LinkedIn: https://linkedin.com/in/sanskar-muneshwar
GitHub: https://github.com/sanskar00-debug | KC7 Cyber: https://kc7cyber.com/profile/Zero-two02

---

## Summary
Junior / L1 SOC Analyst candidate with 2+ years of real SLA-bound production log investigation, multi-server troubleshooting, and Oracle SQL diagnostics across 100+ global enterprise accounts at Foresight Innovations (in support of NCR Atleos). Built practical Python alert-automation, Kafka log-ingestion, and cloud config audit scripts. Completed KC7 Cyber's **Security Analyst I** path (7/7 modules, #4,024 global rank, 310 KQL questions solved) and actively deepening SIEM and packet-analysis fundamentals.

## Technical Skills
- **Used in Work & Projects:** Oracle SQL, MySQL, Python (pandas, scikit-learn, requests, pymongo), KQL (KC7 Cyber), VirusTotal API, Multi-Server Log Triage, Root-Cause Analysis (RCA), SLA Incident Handling, Linux CLI, Apache Kafka (Docker), MongoDB, JSON / REST APIs, Tableau Public, Git.
- **Lab Exposure (Actively Building):** Splunk (Intro Lab), Microsoft Sentinel, Wazuh, Wireshark, Nmap, AbuseIPDB, Windows Event Viewer, Burp Suite (Basics).
- **Fundamentals:** TCP/IP, IPv4/IPv6, DNS, HTTP/HTTPS, Routing & Switching, NetFlow/Syslog Concepts, Operating Systems, DBMS, Data Structures & Algorithms, Pyramid of Pain, CIS Control Concepts.

## Experience

### IBM SkillsBuild & AICTE — Data Analytics with AI Intern
*Aug 2026 – Sep 2026*
- Completed a 6-week internship analyzing operational datasets in Python and SQL to identify outliers, missing patterns, and irregular records.
- Documented an end-to-end modeling notebook (`IBM-SkillsBuild-Housing-AI-Prediction`) covering preprocessing, validation metrics, and clean reporting.

### Foresight Innovations Pvt Ltd (in support of NCR Atleos) — Customer Support Engineer, Infrastructure Diagnostics & Log Analysis
*Mar 2024 – Jun 2026*
- Performed root-cause incident investigations, runtime/network telemetry checks, and multi-server log diagnostics across **100+ global enterprise accounts** under strict SLA response targets.
- Queried enterprise **Oracle SQL** databases and parsed server application logs to isolate errors, authentication failures, latency spikes, and system integrity issues before escalation.
- Partnered with engineering and DBA teams to deliver reproducible log evidence and structured incident timelines, **reducing escalation triage cycles by 25%**.

## Security Projects (Labs & Tooling)
- **SOAR Playbook Script** (`Python, VirusTotal API, REST APIs, JSON`) — https://github.com/sanskar00-debug/security_soar_playbook_engine
  Enriches flagged IPs via VirusTotal API (with mock simulation fallback), runs a local Windows IP-blocking batch script, and posts formatted webhook alerts routed via `webhook_routing_spec.json`. Keeps API keys in `.env` (excluded by `.gitignore`).
- **Real-Time Log Ingestion Pipeline** (`Python, Apache Kafka, Docker, MongoDB, Linux`) — https://github.com/sanskar00-debug/realtime-logstream-ingestion-pipeline
  Local Dockerized Apache Kafka (KRaft) + MongoDB pipeline normalizing mock firewall/auth JSON logs and flagging brute-force spikes (>=5 failed logins) and high-volume transfers (>400 MB).
- **Auth Log Anomaly Clustering** (`Python, Scikit-Learn, K-Means, Pandas`) — https://github.com/sanskar00-debug/security-telemetry-anomaly-engine
  Learning pipeline combining `StandardScaler` and K-Means clustering on sample login/transfer logs to export triage-ready outlier rows (`high_risk_security_alerts.csv`).
- **Cloud Config Audit Script (CSPM)** (`Python, CIS Rules, JSON, Pandas`) — https://github.com/sanskar00-debug/cloud-security-posture-engine
  Checks mock cloud asset JSON configs against declarative CIS-inspired rules (`compliance_rules.json`) for storage exposure, open ingress ports, and IAM MFA/key hygiene.
- **Network Telemetry Dashboard** (`Tableau Public, NetFlow, Syslog, SQL`) — https://github.com/sanskar00-debug/Cisco-Network-Telemetry-Dashboard
  Interactive Tableau Public dashboard on sample syslog/NetFlow events visualizing packet-drop spikes, device health across firewalls/routers/switches, and regional patterns.

## Hands-On Labs
- **KC7 Cyber (`Zero-two02`):** Completed **Security Analyst I (7/7 modules)** | Level 20 | Global Rank **#4,024** | **9,671 pts** | **310 KQL questions solved** | 11 badges | 18.5 hrs active play. Completed *Jojo's Hospital* (61/61), *KQL 101* (30/30, #3,637), *VirusTotal Fundamentals* (43/43, #2,282), *A Scandal in Valdoria* (80/80), and *CloutHaus* (34/34).
- **TryHackMe (`zerotw02`):** Ongoing foundational practice — 12 rooms completed including *Introduction to SIEM*, *Windows & Linux Threat Detection 1*, *Windows/Linux Logging for SOC*, *Network Traffic Basics*, and *Pyramid of Pain*.

## Education & Certifications
- **Bachelor of Engineering (B.E.), Computer Science & Engineering** — SGBAU, Amravati, Maharashtra (2022 – 2026). Coursework: Network Technologies, Operating Systems, DBMS, DSA.
- **Networking Basics** — Cisco Networking Academy (Nov 2026)
- **IBM SkillsBuild Data Analytics with AI Internship Program** — IBM & AICTE (Sep 2026) | ID: `IBMACBHDAI0651`
- **SQL Basics for Beginners** — Saint Louis University / Excelerate (Aug 2026)
