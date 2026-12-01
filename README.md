<div align="center">

<img src="assets/portrait.svg" width="220" alt="Arjit Tripathi"/>

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=36&duration=3000&pause=99999&color=00D9FF&center=true&vCenter=true&repeat=false&width=500&height=60&lines=Arjit+Tripathi" alt="Arjit Tripathi"/>

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=400&size=16&duration=2600&pause=1000&color=8A8A8A&center=true&vCenter=true&repeat=true&width=520&height=30&lines=Backend+%26+Systems+Engineer;Reliability+%C2%B7+Concurrency+%C2%B7+Verification;Applied+ML+Systems" alt="Backend & Systems Engineer · Reliability, Concurrency, Verification · Applied ML Systems"/>

</div>

---

```
CSE @ VIT Vellore (2023–2027)  ·  CGPA 9.21  ·  Merit Scholar
Co-Inventor — Indian Patent Application 202641025497
```

The Greeks once asked a question about a ship repaired so many times that none of its original timber remained:

Was it still the same ship?

Production systems ask the same question differently — through race conditions, silent rewrites, and the slow replacement of everything that once made them work.

I'm Arjit. Still replacing parts. Still learning what survives.

---

## Work

**Applied Scientist Intern (incoming) — Amazon** *(Jan 2027 – Jun 2027)*

**Software Engineering Intern — GatiSoftTech** *(May 2026 – Jul 2026)*

Built EcoAgent, an R&D proof-of-concept for LLM-assisted HVAC energy optimization, with deterministic safety checks between model decisions and EnergyPlus actuators. Profiled a 59s simulation/control cycle, traced the bottleneck to verbose local-LLM generation, and tightened it to ~12s — enabling four reasoning cycles within the 62s simulation window.

**Software Development Intern — Aspire For Her Foundation** *(Dec 2025 – Feb 2026)*

Built an RBAC-enforced multi-tenant dashboard and integrated Cashfree HMAC webhook verification for 300+ users, while establishing GitHub Actions CI/CD peer-review gates after executing a live git-based production rollback.

**Research Intern — India Space Lab** *(Jun – Jul 2025)*

Engineered automated telemetry ingestion ETL pipelines for 15+ flight stability parameters across multi-channel sensor streams, resolving real-world signal noise and data integrity failures while capturing 3 flagged anomalies to cut manual review overhead.

---

## Recognition

![Amazon ML Summer School 2026](https://img.shields.io/badge/Amazon_ML_Summer_School_2026-Selected_(~2.2%25_of_134K%2B)-FF9900?style=flat-square) ![LeetCode](https://img.shields.io/badge/LeetCode-507_solved_%C2%B7_87_Advanced_DP-FFA116?style=flat-square) ![ICEdge 2026](https://img.shields.io/badge/Paper-Accepted_at_ICEdge_2026-00D9FF?style=flat-square)

---

## Results

<sub>Each card links to the repository that produced the number.</sub>

<table><tr>
<td width="50%">
<a href="https://github.com/omni-ar/AACBridge">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-aacbridge-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-aacbridge-light.svg">
  <img src="assets/card-aacbridge-dark.svg" width="420" alt="AACBridge results">
</picture>
</a>
</td>
<td width="50%">
<a href="https://github.com/omni-ar/Alaka">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-alaka-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-alaka-light.svg">
  <img src="assets/card-alaka-dark.svg" width="420" alt="Alaka results">
</picture>
</a>
</td>
</tr><tr>
<td width="50%">
<a href="https://github.com/omni-ar/predictive-aircraft-maintenance">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-predictive-aircraft-maintenance-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-predictive-aircraft-maintenance-light.svg">
  <img src="assets/card-predictive-aircraft-maintenance-dark.svg" width="420" alt="Predictive Maintenance results">
</picture>
</a>
</td>
<td width="50%">
<a href="https://github.com/omni-ar/adaptive-dump-intelligence">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-adaptive-dump-intelligence-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-adaptive-dump-intelligence-light.svg">
  <img src="assets/card-adaptive-dump-intelligence-dark.svg" width="420" alt="ADIOS results">
</picture>
</a>
</td>
</tr></table>

---

## Projects

### [AACBridge — Context-Aware KV-Cache Priming for On-Device LLMs](https://github.com/omni-ar/AACBridge)

`Kotlin · C++ / JNI · llama.cpp · ONNX · Android`

An Android AAC prototype that predicts the likely conversational context from GPS, BLE proximity and time of day, prefills it while the device is idle, and restores the serialized KV cache at interaction time, so only the user's short intent is prefilled. On a OnePlus 11R (Qwen2.5-0.5B, n = 30 per condition), end-to-end latency fell from 19.4 s with ~500-token RAG prefill to 4.6 s (4.24×, Welch t-test p < 0.05). This measures cache restoration against repeated prefill; routing accuracy is evaluated separately. Three-author paper, accepted at ICEdge 2026 (2nd International Conference on Intelligent Computing and Systems at the Edge).

---

### [Alaka — Verified Spend Authorization for AI Agents](https://github.com/omni-ar/Alaka)

`Java 21 · PostgreSQL 16 · TLA+ · Stripe API · Testcontainers`

A kernel between an autonomous agent and a payment rail that guarantees no overspend, at most one charge per idempotency key, and no silent drift between the ledger and the rail, under concurrent requests, retries, lost responses and crashes. The protocol is model-checked in TLA+ (940,994 distinct states), and recorded runs of the Java engine are trace-validated against the spec. In a 50-thread storm against a 10,000 budget, the naive design charged 34,996–49,995; the hardened engine never exceeded 10,000, with zero invariant violations across twelve runs.

---

### [ADIOS — Adaptive Dump Intelligence & Orchestration System](https://github.com/omni-ar/adaptive-dump-intelligence)

`Python · FastAPI · BFS/DFS · Next.js`

![Top 5 / 1500+ Teams](https://img.shields.io/badge/Top_5_%2F_1500%2B_teams-00D9FF?style=flat-square) ![Caterpillar Tech Challenge 2026](https://img.shields.io/badge/Caterpillar_Tech_Challenge_2026-333333?style=flat-square)

Four-person team. I built the planning safety layer: a time-space reservation scheduler with DFS wait-for-graph deadlock detection and a BFS flood-fill validator that rejects any dump cell that would trap trucks inside the polygon. Together they made concurrent dispatch of four trucks deadlock-free. I also built the benchmark harness that replaced placeholder results with measured ones.

---

### [Predictive Maintenance — Aircraft Engine RUL](https://github.com/omni-ar/predictive-aircraft-maintenance)

`Python · scikit-learn · XGBoost · SHAP`

<img src="https://img.shields.io/badge/NASA_C--MAPSS_FD001-00D9FF?style=flat-square"/>

Remaining-useful-life regression on 21-channel NASA C-MAPSS telemetry with 44 degradation-aware features. Engine-level GroupKFold keeps each engine in a single fold; under it, a Random Forest reached RMSE 15.18 ± 1.25 cycles (the single-split 13.1 was optimistic) and MAE 4.57 cycles in the near-failure regime, where a late prediction costs the most. Evaluated with NASA's asymmetric scoring function and SHAP diagnostics.

---

### [HydraSense — Industrial Hydraulic Fault Diagnosis](https://github.com/omni-ar/HydraSense)

`Python · PyTorch · FastAPI · 17-Channel Sensor Data`

![Patent Filed](https://img.shields.io/badge/Patent_Filed-00D9FF?style=flat-square)

Multi-target fault diagnosis on the UCI hydraulic test-rig dataset (17 sensors, up to 100 Hz, 60 s cycles), predicting the condition of five subsystems at once. The gradient-boosting track reaches 0.96–1.00 balanced accuracy per subsystem. A PyTorch track with ordinal heads and class-balanced focal loss is served through FastAPI with input integrity checks. This is the work behind Indian Patent Application 202641025497.

---

## Language Footprint

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/radar-langs-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/radar-langs-light.svg">
  <img src="assets/radar-langs-dark.svg" width="380" alt="Bytes of code per language across public repositories">
</picture>
<br/>
<sub>Bytes of code per language across my public repositories, refreshed daily. This measures volume, not skill.</sub>
</div>

---

## Stack

```
Languages     →  Python, Java, C++, Kotlin, TypeScript, SQL
Backend       →  FastAPI, Spring Boot, Node.js / Express, Celery, Redis, Docker
Frontend      →  React, Next.js, TypeScript, Tailwind CSS
Databases     →  PostgreSQL, MongoDB, SQLite
AI/ML         →  PyTorch, scikit-learn, XGBoost, SHAP, ONNX, llama.cpp, YOLOv8, OpenCV
Verification  →  TLA+ / TLC, JUnit, Testcontainers, Toxiproxy, GitHub Actions
Core CS       →  Data Structures & Algorithms, Operating Systems, DBMS, Computer Networks
```

---

<div align="center">

<img width="60%" src="https://github-readme-activity-graph.vercel.app/graph?username=omni-ar&custom_title=Contribution+Graph&hide_border=true&bg_color=0D1117&color=00D9FF&line=00D9FF&point=FFFFFF&area_color=00D9FF&area=true&title_color=FFFFFF"/>

<br/>

[![Portfolio](https://img.shields.io/badge/Portfolio-00D9FF?style=flat-square&logoColor=black)](https://arjittripathi.vercel.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/arjit-tripathi-213b4a292/)
[![Email](https://img.shields.io/badge/Email-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:arjittripathi3103@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/omni-ar)

<br/>

<sub><i>कर्मण्येवाधिकारस्ते मा फलेषु कदाचन — Gita 2.47</i></sub>

<br/>

<sub>You have the right to perform your duty, not to the fruits of your actions.</sub>

</div>
