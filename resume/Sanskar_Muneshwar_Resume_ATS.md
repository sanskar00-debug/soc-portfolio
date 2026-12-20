# Sanskar D. Muneshwar
**SOC Analyst (L1 / L2) | Cybersecurity & Threat Detection Analyst**
Maharashtra, India | +91-7058431760 | sanskarmuneshwar2004@gmail.com
LinkedIn: https://linkedin.com/in/sanskar-muneshwar | GitHub: https://github.com/sanskar00-debug
TryHackMe: https://tryhackme.com/p/zerotw02 | KC7 Cyber: https://kc7cyber.com/profile/Zero-two02

---

## Professional Summary
Detail-driven SOC Analyst (L1 / L2) and Cybersecurity Analyst with 2+ years of enterprise infrastructure diagnostics, multi-server log investigation, and SLA-bound root-cause triage across 100+ global accounts at Foresight Innovations (in support of NCR Atleos). Proficient in SIEM monitoring and query analysis (Splunk, Microsoft Sentinel, Wazuh, KQL, Oracle SQL), network packet inspection (Wireshark, Nmap), threat intelligence enrichment (VirusTotal, AbuseIPDB), and building Python-based SOAR playbooks, Kafka log pipelines, and CIS cloud posture checks. Ranked #4,333 globally on KC7 Cyber (247 investigations solved) and Top 30% on TryHackMe.

## Technical Skills
- **SIEM, SOC & Threat Intel:** Splunk, Microsoft Sentinel, Wazuh, Windows Event Viewer, KQL (Kusto Query Language), VirusTotal API, AbuseIPDB, Alert Triage, IoC Enrichment, Log Correlation, Root-Cause Analysis (RCA), SOAR Automation, CSPM (CIS Benchmarks).
- **Network Security & Protocols:** Wireshark, Nmap, TCP/IP, IPv4/IPv6, DNS, HTTP/HTTPS, Routing & Switching, NetFlow, Syslog, Packet & Traffic Anomaly Analysis, Perimeter Containment.
- **Scripting, Pipelines & Data:** Python (pandas, scikit-learn, requests, pymongo), SQL (Oracle SQL, MySQL), Linux Shell, Apache Kafka (KRaft/Docker), MongoDB, JSON/Log Parsing, REST APIs, ChatOps Webhooks, Tableau Public.
- **Foundations & Security Domains:** Operating Systems (Windows & Linux), DBMS, Data Structures & Algorithms, Behavioral Anomaly Detection (K-Means), Pyramid of Pain, Brute-Force & Exfiltration Detection.

## Professional Experience

### IBM SkillsBuild & AICTE — Data Analytics with AI Intern
*Aug 2026 – Sep 2026*
- Completed a 6-week structured program analyzing operational datasets in Python and SQL to surface anomalies, outliers, and irregular behavioral patterns relevant to security telemetry and risk triage.
- Built and documented an end-to-end predictive modeling notebook (`IBM-SkillsBuild-Housing-AI-Prediction`), applying feature preprocessing, validation metrics, and reproducible reporting workflows.

### Foresight Innovations Pvt Ltd (in support of NCR Atleos) — Customer Support Engineer, Infrastructure Diagnostics & Log Analysis
*Mar 2024 – Jun 2026 (15 Mar 2024 – 6 Jun 2026)*
- Executed root-cause incident investigations, network/runtime telemetry monitoring, and multi-server log diagnostics across **100+ global enterprise accounts** under strict SLA response baselines.
- Queried enterprise **Oracle SQL** databases and parsed server application logs to isolate abnormal activity, authentication failures, latency spikes, and system integrity issues before service escalation.
- Partnered with engineering and DBA teams to deliver reproducible log evidence, timeline reconstructions, and structured handoff notes, **reducing escalation triage cycles by 25%**.

## Security & Detection Engineering Projects

### Security SOAR Playbook Engine & ChatOps Pipeline
*Python, VirusTotal API, REST APIs, JSON* — https://github.com/sanskar00-debug/security_soar_playbook_engine
- Engineered a decoupled SOAR engine (`webhook_routing_spec.json`) that intercepts detection alerts, enriches adversary IPs via the **VirusTotal API** with automatic simulation fallback, triggers perimeter IP isolation playbooks, and dispatches color-coded ChatOps incident cards to accelerate Tier-1 triage.
- Enforced zero-trust secret handling via environment variables (`.env.example` / `.gitignore`) to prevent API key exposure in version control.

### Real-Time Threat Ingestion & SIEM Log Streaming Pipeline
*Python, Apache Kafka, Docker, MongoDB, Linux* — https://github.com/sanskar00-debug/realtime-logstream-ingestion-pipeline
- Architected a containerized **Apache Kafka (KRaft)** and **MongoDB** pipeline using `kafka-python-ng` and `pymongo` to sanitize and normalize multi-server firewall telemetry feeds, **reducing target query latency by 20%**.
- Implemented real-time triage rules inside the stream consumer flagging **brute-force vectors** (>=5 sequential failed logins) and **data exfiltration spikes** (>400 MB transfer velocity) for immediate SOC review.

### Security Telemetry Anomaly Detection & Threat Clustering Engine
*Python, Scikit-Learn, K-Means, Pandas* — https://github.com/sanskar00-debug/security-telemetry-anomaly-engine
- Built an unsupervised ML pipeline applying `StandardScaler` normalization and **K-Means clustering** over failed login counts, session durations, and payload volumes to isolate insider-threat and exfiltration outliers without labeled attack signatures.
- Automated SIEM-ready alert exports (`high_risk_security_alerts.csv`) structured for ingestion into Splunk, Elastic, or Microsoft Sentinel triage queues.

### Cloud Security Posture Engine (CSPM)
*Python, CIS Benchmarks, JSON, Pandas* — https://github.com/sanskar00-debug/cloud-security-posture-engine
- Developed a declarative policy-auditing engine (`compliance_rules.json`) scanning cloud asset inventories across **storage** (public exposure, encryption), **network** (unrestricted edge ports), and **identity** (MFA, key lifecycle), exporting normalized drift reports (`cloud_compliance_drift_report.csv`).

### Cisco Enterprise Network Telemetry & Incident Dashboard
*Tableau Public, NetFlow, Syslog, SQL, Python* — https://github.com/sanskar00-debug/Cisco-Network-Telemetry-Dashboard
- Built an interactive telemetry monitor tracking **6,400+ simulated network transactions** across firewalls, core routers, and edge switches to pinpoint packet-drop spikes, bandwidth anomalies, and regional threat clusters across cloud availability zones.

## Hands-On Labs & Threat Hunting
- **KC7 Cyber (`Zero-two02`):** Level 20 | Global Rank **#4,333** | **9,047 points** | **247 questions solved** | 9 badges | 16+ hrs active play | *Security Analyst I* path (6/7 modules). Completed *KQL 101* (30/30, #3,637), *VirusTotal Fundamentals* (43/43, #2,282), *A Scandal in Valdoria* (80/80), *CloutHaus* (34/34), and *A Rap Beef* (35/35).
- **TryHackMe (`zerotw02`):** Rank **0x3 Pathfinder (Top 30%, Silver League)** | **11 rooms completed** including Medium detection labs *Windows Threat Detection 1* & *Linux Threat Detection 1*, plus *Windows/Linux Logging for SOC*, *Network Traffic Basics*, and *Pyramid of Pain*.

## Education & Certifications
- **Bachelor of Engineering (B.E.), Computer Science & Engineering** — Sant Gadge Baba Amravati University (SGBAU), Amravati, Maharashtra (2022 – 2026). Coursework: Network Technologies, Operating Systems, DBMS, DSA.
- **Networking Basics** — Cisco Networking Academy (Nov 2026)
- **IBM SkillsBuild Data Analytics with AI Internship Program** — IBM & AICTE (Sep 2026) | Credential ID: `IBMACBHDAI0651`
- **SQL Basics for Beginners** — Saint Louis University / Excelerate (Aug 2026)
