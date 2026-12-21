/* ==========================================================
   Sanskar D. Muneshwar — Portfolio Interactions
   ========================================================== */

const CONSOLE_SNIPPETS = {
  soar: {
    file: "soar_playbook_engine.py",
    source: "Source: github.com/sanskar00-debug/security_soar_playbook_engine",
    raw: `[!] No valid VirusTotal API key detected. Simulation mode: 198.51.100.72
[+] Launching containment playbook: playbooks\\automated_ip_containment.bat
[*] Initiating Playbook Workflow for Incident: sess_4412
[+] Injecting dynamic network drops for threat vector: 198.51.100.72
[SUCCESS] Containment rules applied. Traffic isolated.
[+] Dispatching ChatOps Incident Card via webhook_routing_spec.json`,
    html: [
      `<span class="c-line"><span class="c-amber">[!]</span> Simulation fallback ready for VirusTotal IP: <span class="c-cyan">198.51.100.72</span></span>`,
      `<span class="c-line"><span class="c-green">[+]</span> Playbook launched: <span class="c-cyan">automated_ip_containment.bat</span></span>`,
      `<span class="c-line"><span class="c-dim">[*]</span> Initiating workflow for Incident: <span class="c-amber">sess_4412</span></span>`,
      `<span class="c-line"><span class="c-green">[+]</span> Establishing connection to boundary defense...</span>`,
      `<span class="c-line"><span class="c-green">[+]</span> Injecting dynamic drop rule: <span class="c-red">198.51.100.72</span></span>`,
      `<span class="c-line"><span class="c-green">[SUCCESS]</span> Threat vector isolated at perimeter.</span>`,
      `<span class="c-line"><span class="c-cyan">[+]</span> Color-coded ChatOps alert dispatched to SOC webhook.</span>`
    ].join("")
  },
  kafka: {
    file: "real_consumer.py (Kafka KRaft -> MongoDB)",
    source: "Source: github.com/sanskar00-debug/realtime-logstream-ingestion-pipeline",
    raw: `# Stream Triage Rules (localhost:9092 -> mongodb://localhost:27017)
if event["failed_logins"] >= 5:
    flag = "BRUTE_FORCE_VECTOR"
elif event["payload_mb"] > 400.0:
    flag = "DATA_EXFILTRATION_VECTOR"
else:
    flag = "NORMAL_BASELINE"
# Result: -20% target query latency vs. unnormalized logs`,
    html: [
      `<span class="c-line"><span class="c-dim"># Broker: Docker Kafka (KRaft :9092) -> MongoDB (:27017)</span></span>`,
      `<span class="c-line"><span class="c-cyan">if</span> event[<span class="c-amber">"failed_logins"</span>] &gt;= <span class="c-green">5</span>:</span>`,
      `<span class="c-line">    alert = <span class="c-red">"BRUTE_FORCE_VECTOR"</span></span>`,
      `<span class="c-line"><span class="c-cyan">elif</span> event[<span class="c-amber">"payload_mb"</span>] &gt; <span class="c-green">400.0</span>:</span>`,
      `<span class="c-line">    alert = <span class="c-red">"DATA_EXFILTRATION_VECTOR"</span></span>`,
      `<span class="c-line"><span class="c-cyan">else</span>:</span>`,
      `<span class="c-line">    alert = <span class="c-green">"AUTHORIZED_BASELINE"</span></span>`,
      `<span class="c-line"><span class="c-dim"># Outcome: 20% reduction in target query latency</span></span>`
    ].join("")
  },
  kmeans: {
    file: "documents/high_risk_security_alerts.csv",
    source: "Source: github.com/sanskar00-debug/security-telemetry-anomaly-engine",
    raw: `session_id,source_ip,failed_logins,payload_mb,assigned_cluster,risk_level
sess_9021,192.168.1.104,24,12.4,1,HIGH_RISK_BRUTE_FORCE
sess_4412,10.0.4.52,1,4210.8,2,CRITICAL_EXFILTRATION`,
    html: [
      `<span class="c-line"><span class="c-dim"># Unsupervised K-Means + StandardScaler SIEM Export</span></span>`,
      `<span class="c-line"><span class="c-cyan">session_id,source_ip,failed,payload_mb,cluster,risk_level</span></span>`,
      `<span class="c-line">sess_9021,<span class="c-amber">192.168.1.104</span>,24,12.4,1,<span class="c-amber">HIGH_RISK_BRUTE_FORCE</span></span>`,
      `<span class="c-line">sess_4412,<span class="c-red">10.0.4.52</span>,1,4210.8,2,<span class="c-red">CRITICAL_EXFILTRATION</span></span>`,
      `<span class="c-line"></span>`,
      `<span class="c-line"><span class="c-dim"># Cluster 0: Authorized Baseline (90-95%)</span></span>`,
      `<span class="c-line"><span class="c-dim"># Ready for Splunk / Sentinel / Elastic ingestion</span></span>`
    ].join("")
  }
};

const CASE_STUDIES = {
  soar: {
    category: "SOAR & CHATOPS AUTOMATION",
    title: "Security SOAR Playbook Engine",
    problem: "Tier-1 SOC analysts lose valuable response minutes manually looking up suspicious IPs, writing escalation tickets, and executing perimeter blocks across disconnected consoles.",
    architecture: `[Detection Output]\n  └─► soar_playbook_engine.py (Python + requests)\n        ├─► VirusTotal API Enrichment (dual-mode simulation fallback)\n        ├─► config/webhook_routing_spec.json (declarative routing)\n        ├─► playbooks/automated_ip_containment.bat (perimeter block)\n        └─► Color-Coded ChatOps Webhook Card (SOC channel)`,
    highlights: [
      "Decoupled routing logic from Python execution using a declarative JSON specification schema.",
      "Zero-trust credential hygiene via .env.example and .gitignore preventing leaked API keys.",
      "Fail-safe simulation fallback keeps triage pipelines testable when live API keys are absent."
    ],
    repo: "https://github.com/sanskar00-debug/security_soar_playbook_engine"
  },
  kafka: {
    category: "STREAMING SIEM & LOG PIPELINE",
    title: "Real-Time Threat Ingestion & Log Pipeline",
    problem: "Raw multi-server firewall telemetry arrives inconsistently and causes slow query response times during active investigations when stored without normalization.",
    architecture: `[real_producer.py]\n  └─► Apache Kafka (KRaft mode · Docker · :9092)\n        └─► real_consumer.py (sanitization + triage rules)\n              ├─► Brute-Force Rule: failed_logins >= 5\n              ├─► Exfiltration Rule: payload_mb > 400.0 MB\n              └─► MongoDB Document Store (Docker · :27017)`,
    highlights: [
      "Built fully containerized orchestration with Docker Kafka (KRaft) and MongoDB.",
      "Standardizes inconsistent JSON field keys before indexing to stop downstream query failures.",
      "Reduced target query latency by 20% while classifying live brute-force and exfiltration alerts."
    ],
    repo: "https://github.com/sanskar00-debug/realtime-logstream-ingestion-pipeline"
  },
  kmeans: {
    category: "UNSUPERVISED ML THREAT DETECTION",
    title: "Security Telemetry Anomaly Engine",
    problem: "Static signature rules generate alert fatigue while missing low-and-slow credential stuffing or novel exfiltration patterns with no historical labels.",
    architecture: `[Raw Auth Telemetry: failed logins, duration, payload MB]\n  └─► StandardScaler Z-Score Normalization\n        └─► K-Means Clustering (Euclidean Distance)\n              ├─► Cluster 0: Authorized Baseline (90–95%)\n              ├─► Cluster 1: HIGH_RISK_BRUTE_FORCE\n              └─► Cluster 2: CRITICAL_EXFILTRATION\n                    └─► documents/high_risk_security_alerts.csv`,
    highlights: [
      "Requires zero labeled attack datasets—resilient against modified or zero-day patterns.",
      "Prevents scalar dominance between discrete login counters and multi-GB payload transfers.",
      "Exports clean CSV artifacts ready for Splunk, Elastic, or Microsoft Sentinel ingestion."
    ],
    repo: "https://github.com/sanskar00-debug/security-telemetry-anomaly-engine"
  },
  cspm: {
    category: "CLOUD SECURITY POSTURE MANAGEMENT",
    title: "Cloud Security Posture Engine (CSPM)",
    problem: "Configuration drift in cloud storage, ingress rules, and identity policies frequently exposes enterprise assets before periodic manual audits catch them.",
    architecture: `[data/mock_cloud_infrastructure.json]\n  └─► cloud_cspm_audit_engine.py\n        ├─► Policy Rules: config/compliance_rules.json (CIS)\n        ├─► Storage (public exposure / at-rest encryption)\n        ├─► Network (unrestricted edge ports)\n        ├─► Identity (MFA enforcement / key lifecycle)\n        └─► cloud_compliance_drift_report.csv`,
    highlights: [
      "Declarative JSON rule definitions separate policy baselines from audit engine code.",
      "Evaluates three high-impact cloud risk vectors across multi-tier infrastructure assets.",
      "Exports normalized CSV drift logs directly consumable by BI and SOC dashboards."
    ],
    repo: "https://github.com/sanskar00-debug/cloud-security-posture-engine"
  },
  cisco: {
    category: "NETWORK TELEMETRY & VISUALIZATION",
    title: "Cisco Enterprise Network Telemetry Monitor",
    problem: "Distributed network hardware generates dense syslog and NetFlow data where sudden packet-drop spikes and regional anomalies are hard to spot in raw tables.",
    architecture: `[Syslog & NetFlow Events — 6,400+ simulated transactions]\n  └─► Normalized SQL Storage (MySQL / Oracle SQL)\n        └─► Python Anomaly Filtering\n              └─► Interactive Tableau Public Command Dashboard`,
    highlights: [
      "Unified hardware health mapping across Firewalls, Core Routers, and Edge Switches.",
      "Granular timeline tracking bandwidth velocity and consecutive packet-drop anomalies.",
      "Public live interactive dashboard hosted on Tableau Public."
    ],
    repo: "https://github.com/sanskar00-debug/Cisco-Network-Telemetry-Dashboard",
    demo: "https://public.tableau.com/views/Book1_17925810876030/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link"
  },
  "ai-data": {
    category: "DATA ENGINEERING & ANALYTICS",
    title: "AI-Powered Opportunity Analytics",
    problem: "Evaluating large-scale registration and participation cohorts required structured cleaning and multi-dimensional KPI tracking.",
    architecture: `[8,500+ Academic Opportunity Records]\n  └─► Python & Pandas ETL Pipeline\n        └─► Geographic & Milestone Engagement Dashboard`,
    highlights: [
      "Processed 8,500+ records tracking engagement milestones and geographic trends.",
      "Demonstrates clean Python data pipeline practices complementing security telemetry work."
    ],
    repo: "https://github.com/sanskar00-debug/AI-Powered-Data-Analysis-Team-15"
  },
  brief: {
    category: "AI AUTOMATION WORKFLOW",
    title: "Multi-Stage AI Executive Brief System",
    problem: "Analysts and leaders spend hours condensing dense, unstructured reports into verified executive summaries.",
    architecture: `[Unstructured Report Input]\n  └─► 3-Stage Prompt Chain (Streamlit + LangChain + Gemini API)\n        └─► Structured Executive Brief with Integrity Checks`,
    highlights: [
      "Multi-stage verification reduces hallucinated numbers in board-ready summaries.",
      "Showcases practical API orchestration and structured output validation."
    ],
    repo: "https://github.com/sanskar00-debug/Multi-Stage-AI-Productivity-System"
  },
  ecoroute: {
    category: "IOT TELEMETRY & OPTIMIZATION",
    title: "EcoRoute AI — Predictive Route Optimizer",
    problem: "Static municipal collection routes cause unnecessary fuel consumption and missed overflow events.",
    architecture: `[Real-Time IoT Bin Telemetry]\n  └─► Predictive Demand Engine (Python)\n        └─► Dynamic Truck Routing (up to 30% emissions cut)`,
    highlights: [
      "Applies real-time telemetry ingestion concepts to physical IoT infrastructure.",
      "Models dynamic optimization delivering up to 30% projected carbon reduction."
    ],
    repo: "https://github.com/sanskar00-debug/EcoRoute-AI"
  }
};

document.addEventListener("DOMContentLoaded", () => {
  /* Theme toggle with persistence */
  const root = document.documentElement;
  const themeBtn = document.getElementById("themeToggle");
  const savedTheme = localStorage.getItem("sdm-theme");
  if (savedTheme === "light" || savedTheme === "dark") {
    root.setAttribute("data-theme", savedTheme);
  }
  const syncThemeIcon = () => {
    const isLight = root.getAttribute("data-theme") === "light";
    document.getElementById("themeIcon").innerHTML = isLight
      ? `<path d="M21 12.79A9 9 0 1 1 11.21 3a7 7 0 0 0 9.79 9.79z"/>`
      : `<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>`;
  };
  syncThemeIcon();
  themeBtn.addEventListener("click", () => {
    const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
    root.setAttribute("data-theme", next);
    localStorage.setItem("sdm-theme", next);
    syncThemeIcon();
  });

  /* Mobile nav toggle */
  const menuToggle = document.getElementById("menuToggle");
  const navLinks = document.getElementById("navLinks");
  menuToggle.addEventListener("click", () => navLinks.classList.toggle("open"));
  navLinks.querySelectorAll("a").forEach(a => a.addEventListener("click", () => navLinks.classList.remove("open")));

  /* Scroll-spy active nav */
  const sections = [...document.querySelectorAll("section[id]")];
  const links = [...navLinks.querySelectorAll("a")];
  const onScroll = () => {
    const y = window.scrollY + 130;
    let activeId = "";
    for (const s of sections) {
      if (s.offsetTop <= y) activeId = s.id;
    }
    links.forEach(l => l.classList.toggle("active", l.getAttribute("href") === `#${activeId}`));
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Toast + Clipboard helper */
  const toast = document.getElementById("toast");
  let toastTimer;
  const showToast = (msg) => {
    toast.textContent = msg;
    toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("show"), 2300);
  };

  const copyText = async (text, label) => {
    try {
      await navigator.clipboard.writeText(text);
      showToast(label || "Copied to clipboard");
    } catch {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
      showToast(label || "Copied to clipboard");
    }
  };

  document.querySelectorAll("[data-copy]").forEach(btn => {
    btn.addEventListener("click", () => copyText(btn.dataset.copy, btn.dataset.label));
  });

  /* Smart Email Me modal (avoids dead mailto: clicks when no desktop mail app is set) */
  const emailMeBtn = document.getElementById("emailMeBtn");
  if (emailMeBtn) {
    emailMeBtn.addEventListener("click", () => {
      const email = "sanskarmuneshwar2004@gmail.com";
      const subject = encodeURIComponent("SOC / Cybersecurity Analyst Opportunity");
      const gmailUrl = `https://mail.google.com/mail/?view=cm&fs=1&to=${email}&su=${subject}`;
      const mailtoUrl = `mailto:${email}?subject=${subject}`;
      modalCat.textContent = "DIRECT CONTACT";
      modalTitle.textContent = "Get in Touch";
      modalContent.innerHTML = `
        <div class="modal-section">
          <h4>Email Address</h4>
          <p class="mono" style="color:var(--text);font-size:0.98rem;">${email}</p>
        </div>
        <div class="modal-section">
          <h4>Choose how to send your message</h4>
          <p>Some browsers ignore <code>mailto:</code> links if no desktop mail app is configured. Pick whichever option works best for you:</p>
        </div>
        <div class="modal-actions">
          <a class="btn btn-primary btn-sm" href="${gmailUrl}" target="_blank" rel="noopener">Open in Gmail Web</a>
          <a class="btn btn-secondary btn-sm" href="${mailtoUrl}">Open Mail App</a>
          <button class="btn btn-secondary btn-sm" type="button" id="modalCopyEmail">Copy Email</button>
        </div>
      `;
      const copyBtn = document.getElementById("modalCopyEmail");
      if (copyBtn) copyBtn.addEventListener("click", () => copyText(email, "Email address copied"));
      backdrop.classList.add("open");
    });
  }

  /* Interactive Console tabs */
  let activeConsoleKey = "soar";
  const consoleBody = document.getElementById("consoleBody");
  const consoleFile = document.getElementById("consoleFile");
  const consoleSource = document.getElementById("consoleSource");
  const renderConsole = (key) => {
    activeConsoleKey = key;
    const item = CONSOLE_SNIPPETS[key];
    consoleBody.innerHTML = item.html;
    consoleFile.textContent = item.file;
    consoleSource.textContent = item.source;
    document.querySelectorAll(".console-tab").forEach(tab => {
      const on = tab.dataset.console === key;
      tab.classList.toggle("active", on);
      tab.setAttribute("aria-selected", String(on));
    });
  };
  renderConsole("soar");
  document.querySelectorAll(".console-tab").forEach(tab => {
    tab.addEventListener("click", () => renderConsole(tab.dataset.console));
  });
  document.getElementById("consoleCopyBtn").addEventListener("click", () => {
    copyText(CONSOLE_SNIPPETS[activeConsoleKey].raw, "Artifact snippet copied");
  });

  /* Project filtering (queries live DOM so dynamically loaded JSON projects work) */
  const filterBtns = document.querySelectorAll(".filter-btn");
  filterBtns.forEach(btn => {
    btn.addEventListener("click", () => {
      const f = btn.dataset.filter;
      filterBtns.forEach(b => b.classList.toggle("active", b === btn));
      document.querySelectorAll(".project-card").forEach(c => {
        const show = f === "all" || c.dataset.category === f;
        c.classList.toggle("hidden", !show);
      });
    });
  });

  /* Case Study Modal */
  const backdrop = document.getElementById("modalBackdrop");
  const modalTitle = document.getElementById("modalTitle");
  const modalCat = document.getElementById("modalCategory");
  const modalContent = document.getElementById("modalContent");

  const closeModal = () => backdrop.classList.remove("open");
  document.getElementById("modalClose").addEventListener("click", closeModal);
  backdrop.addEventListener("click", (e) => { if (e.target === backdrop) closeModal(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeModal(); });

  /* Interactive Threat Detection Radar blips */
  const radarReadout = document.getElementById("radarReadout");
  const openCaseById = (id) => {
    const data = CASE_STUDIES[id];
    if (!data) return;
    modalCat.textContent = data.category;
    modalTitle.textContent = data.title;
    const demoBtn = data.demo
      ? `<a class="btn btn-secondary btn-sm" href="${data.demo}" target="_blank" rel="noopener">Open Live Tableau Demo</a>`
      : "";
    modalContent.innerHTML = `
      <div class="modal-section">
        <h4>Operational Problem</h4>
        <p>${data.problem}</p>
      </div>
      <div class="modal-section">
        <h4>Architecture &amp; Data Flow</h4>
        <pre class="modal-pre">${data.architecture}</pre>
      </div>
      <div class="modal-section">
        <h4>Key Engineering Highlights</h4>
        <ul>${data.highlights.map(h => `<li>${h}</li>`).join("")}</ul>
      </div>
      <div class="modal-actions">
        <a class="btn btn-primary btn-sm" href="${data.repo}" target="_blank" rel="noopener">View Source on GitHub</a>
        ${demoBtn}
      </div>
    `;
    backdrop.classList.add("open");
  };

  document.querySelectorAll("[data-radar-case]").forEach(blip => {
    blip.addEventListener("mouseenter", () => {
      if (radarReadout) radarReadout.textContent = blip.dataset.radarLabel;
    });
    blip.addEventListener("mouseleave", () => {
      if (radarReadout) radarReadout.textContent = "4 signals · Click blip";
    });
    blip.addEventListener("click", () => openCaseById(blip.dataset.radarCase));
  });

  /* Hydrate future projects dynamically from data/projects.json */
  const projectsGrid = document.getElementById("projectsGrid");
  const bindCardEvents = () => {
    document.querySelectorAll("[data-case]").forEach(btn => {
      if (btn.dataset.bound) return;
      btn.dataset.bound = "1";
      btn.addEventListener("click", () => openCaseById(btn.dataset.case));
    });
  };
  bindCardEvents();

  const applyActiveFilter = () => {
    const activeBtn = document.querySelector(".filter-btn.active");
    const f = activeBtn ? activeBtn.dataset.filter : "all";
    document.querySelectorAll(".project-card").forEach(c => {
      const show = f === "all" || c.dataset.category === f;
      c.classList.toggle("hidden", !show);
    });
  };

  fetch("data/projects.json", { cache: "no-store" })
    .then(res => (res.ok ? res.json() : Promise.reject(new Error(res.statusText))))
    .then(payload => {
      if (payload.githubRepoCount) {
        const badge = document.getElementById("githubRepoBadge");
        if (badge) badge.textContent = `${payload.githubRepoCount} Public Repos`;
      }
      if (!projectsGrid || !Array.isArray(payload.projects) || !payload.projects.length) return;

      // Update CASE_STUDIES map from JSON so newly added projects work in the modal automatically
      payload.projects.forEach(p => {
        if (p.id && p.caseStudy) {
          CASE_STUDIES[p.id] = {
            category: p.caseStudy.category,
            title: p.title,
            problem: p.caseStudy.problem,
            architecture: p.caseStudy.architecture,
            highlights: p.caseStudy.highlights,
            repo: p.caseStudy.repo || p.ctaUrl,
            demo: p.caseStudy.demo
          };
        }
      });

      const ctaCard = projectsGrid.querySelector(".project-cta-card");
      const cardsHtml = payload.projects.map(p => {
        const tone = p.badgeTone || "cyan";
        const tagsHtml = (p.tags || []).map(t => `<span class="tag">${escapeHtml(t)}</span>`).join("");
        return `
          <article class="project-card" data-category="${escapeHtml(p.category || "detection")}">
            <div class="project-top">
              <span class="badge badge-${escapeHtml(tone)}">${escapeHtml(p.badge || "Project")}</span>
              <span class="mono" style="font-size:0.72rem;color:var(--text-dim);">${escapeHtml(p.lang || "")}</span>
            </div>
            <h3>${escapeHtml(p.title)}</h3>
            <p class="project-summary">${escapeHtml(p.summary)}</p>
            <div class="project-impact">${escapeHtml(p.impact || "")}</div>
            <div class="tag-row">${tagsHtml}</div>
            <div class="project-foot">
              <button class="btn btn-secondary btn-sm" type="button" data-case="${escapeHtml(p.id)}">${escapeHtml(p.primaryLabel || "Case Study")}</button>
              <a class="btn btn-primary btn-sm" href="${escapeHtml(p.ctaUrl)}" target="_blank" rel="noopener">${escapeHtml(p.ctaLabel || "GitHub")}</a>
            </div>
          </article>`;
      }).join("");

      projectsGrid.innerHTML = cardsHtml;
      if (ctaCard) projectsGrid.appendChild(ctaCard);
      const allBtn = document.querySelector('.filter-btn[data-filter="all"]');
      if (allBtn) allBtn.textContent = `All (${payload.projects.length})`;
      bindCardEvents();
      applyActiveFilter();
    })
    .catch(() => {
      // Offline file:// preview keeps built-in static HTML cards intact.
    });

  /* Dynamic Threat Hunting & SOC Labs Hydration from data/labs.json */
  const setText = (id, value) => {
    const el = document.getElementById(id);
    if (el && value !== undefined && value !== null) el.textContent = value;
  };

  const escapeHtml = (str) => String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");

  fetch("data/labs.json", { cache: "no-store" })
    .then(res => (res.ok ? res.json() : Promise.reject(new Error(res.statusText))))
    .then(data => {
      if (data.lastUpdated) {
        setText("labsUpdated", `Synced: ${data.lastUpdated}`);
      }

      const kc7 = data.kc7;
      if (kc7) {
        setText("heroKc7Chip", `KC7 Cyber · ${kc7.globalRank}`);
        setText("kpiKc7Rank", kc7.globalRank);
        setText("kpiKc7Meta", `${kc7.points} pts · ${kc7.questionsSolved} questions solved`);
        setText("kc7Handle", `@${kc7.handle} · Level ${kc7.level} · ${kc7.title}`);
        if (kc7.hoursPlayed) setText("kc7Hours", `${kc7.hoursPlayed} hrs`);
        if (kc7.streakDays !== undefined) setText("kc7Streak", `${kc7.streakDays} days`);
        if (kc7.gamesPlayed !== undefined && kc7.gamesTotal !== undefined) {
          setText("kc7Games", `${kc7.gamesPlayed} / ${kc7.gamesTotal}`);
        }
        const kc7Verify = document.getElementById("kc7VerifyLink");
        if (kc7Verify && kc7.profileUrl) kc7Verify.href = kc7.profileUrl;

        const kc7Stats = document.getElementById("kc7Stats");
        if (kc7Stats) {
          kc7Stats.innerHTML = [
            [kc7.globalRank, "Global Rank"],
            [kc7.points, "Total Points"],
            [kc7.questionsSolved, "Questions"],
            [kc7.badges, "Badges"]
          ].map(([v, l]) => `<div class="lab-stat"><strong>${escapeHtml(v)}</strong><span>${escapeHtml(l)}</span></div>`).join("");
        }

        if (kc7.careerPath) {
          const pct = Math.round((kc7.careerPath.completed / Math.max(1, kc7.careerPath.total)) * 100);
          setText("kc7PathName", `Career Path: ${kc7.careerPath.name}`);
          setText("kc7PathMeta", `${kc7.careerPath.completed} / ${kc7.careerPath.total} modules (${pct}%)`);
          const fill = document.getElementById("kc7PathFill");
          if (fill) fill.style.width = `${pct}%`;
        }

        const kc7List = document.getElementById("kc7List");
        if (kc7List && Array.isArray(kc7.investigations)) {
          kc7List.innerHTML = kc7.investigations
            .map(item => `<li class="room-item"><span class="room-name">${escapeHtml(item.name)}</span><span class="room-meta">${escapeHtml(item.meta)}</span></li>`)
            .join("");
        }
      }

      const thm = data.tryhackme;
      if (thm) {
        setText("heroThmChip", `TryHackMe · ${thm.ranking}`);
        setText("kpiThmRank", thm.ranking);
        setText("kpiThmMeta", `${thm.league} · ${thm.roomsCompleted} SOC rooms`);
        setText("thmHandle", `@${thm.handle} · ${thm.rankTitle} · ${thm.league}`);
        const thmVerify = document.getElementById("thmVerifyLink");
        if (thmVerify && thm.profileUrl) thmVerify.href = thm.profileUrl;

        const thmStats = document.getElementById("thmStats");
        if (thmStats) {
          thmStats.innerHTML = [
            [thm.ranking, "Ranking"],
            [thm.roomsCompleted, "Rooms Done"],
            [thm.yearlyEvents, "2026 Events"],
            [`${thm.bestStreakDays} days`, "Best Streak"]
          ].map(([v, l]) => `<div class="lab-stat"><strong>${escapeHtml(v)}</strong><span>${escapeHtml(l)}</span></div>`).join("");
        }

        const thmBadgeLink = document.querySelector(".thm-custom-badge");
        if (thmBadgeLink && thm.profileUrl) thmBadgeLink.href = thm.profileUrl;
        const badgeName = document.getElementById("thmBadgeName");
        if (badgeName) {
          badgeName.innerHTML = `${escapeHtml(thm.handle)} <span class="thm-badge-league" id="thmBadgeLeague">${escapeHtml(thm.league.replace(" League", ""))}</span>`;
        }
        setText("thmBadgeRank", `${thm.rankTitle} · ${thm.ranking} · ${thm.roomsCompleted} Rooms`);

        if (thm.streakBadges) setText("thmStreakBadges", thm.streakBadges);
        const thmFill = document.getElementById("thmProgressFill");
        if (thmFill && typeof thm.progressPercent === "number") thmFill.style.width = `${thm.progressPercent}%`;

        const thmList = document.getElementById("thmList");
        if (thmList && Array.isArray(thm.rooms)) {
          thmList.innerHTML = thm.rooms
            .map(room => {
              const cls = room.tone === "amber" ? "badge badge-amber" : "badge badge-green";
              return `<li class="room-item"><span class="room-name">${escapeHtml(room.name)}</span><span class="${cls}">${escapeHtml(room.meta)}</span></li>`;
            })
            .join("");
        }
      }
    })
    .catch(() => {
      // Opening index.html directly via file:// keeps the built-in static snapshot intact.
    });
});
