# Gemini 4 Carbon benchmarks vs Opus 5.5 / GPT-6.3 Astra / Gemini 4 Neon / Sonnet 5.5, and upcoming Gemini models (as of December 15, 2026)

Scope and conventions. These notes cover only Gemini 4 Carbon and upcoming Google Gemini models. Results the earlier notes already logged (in `Best AI models for CyberPatriot/`) are reused only where the comparison table needs them, and each keeps its original source. Labels used:
- **[VENDOR]**: Google (or another lab) ran it or reports it about its own model.
- **[INDEPENDENT]**: third-party leaderboard or paper.
- **[PRESS]**: reputable outlet.
- **[SECONDARY]**: blog or aggregator.
- **[LEAK/RUMOR]**: X posts, Arena sightings, code strings.

Every number carries the date of its source. Most of the new primary material comes from three Google PDFs, whose text I extracted locally:
- Carbon model card (Nov 2026)
- Carbon "Model evaluation" methodology/results PDF (results "as of October 2026")
- Carbon Safety & Security Report (Nov 2026)

Their results tables are images; I read them by rendering the pages.

## Q0. Can a CyberPatriot student actually use Gemini 4 Carbon? (correcting the "Ultra-only" premise)

### Takeaway
The user is right. Since **Nov 23, 2026**, Gemini 4 Carbon is included in **Google Antigravity on the paid $19.99 Google AI Pro plan**, as well as Ultra and Enterprise. It is **not** on Free or AI Plus. Its maximum effort in Antigravity is "High". In the **Gemini app** Carbon is still Ultra-only. The public Carbon is not the same as the cyber-permissive Carbon that produced Google's headline cyber scores: that version is available only to verified defenders through the **Fairwind Program**.

### Cited Findings
- **[OFFICIAL] Antigravity docs (fetched Dec 15, 2026):**
  - "Gemini 4 Carbon is included on paid Google AI Pro plans," and it is also listed for Ultra and Enterprise.
  - Carbon, like Neon, is not available on Free or Plus. "Gemini 4 Hydrogen is available on all plans."
  - Carbon's thinking selector offers **Low / Medium / High** only, with no "Extra" level; Neon and Hydrogen add Extra.
  - Claude Opus 5.5 (thinking) and Claude Sonnet 5.5 (thinking) are "Available on Google AI Pro for non-trial subscriptions only."
  - Usage is metered by a "Weekly Limit" and a "Five Hour Limit." No GPT models are listed.
  - The page shows no update date. — [Antigravity: Choose a model](https://antigravity.google/docs/models/)
- **[PRESS] 9to5Google (Nov 23, 2026):**
  - Carbon became available to paid AI Pro subscribers in Antigravity; previously it required AI Ultra.
  - Google is "resetting Gemini quotas for everyone on Antigravity." An earlier caching change "increased the amount you can get done in quota by 22%."
  - Hydrogen is opening to all users, and Orchestrator/Executor model-pair and effort settings were added.
  - Gemini 4 Argon and 3.8 Flash leave Antigravity on Nov 30.
  - Varun Mohan of Google DeepMind posted about the change on X. The article does not say Carbon reached the Gemini app for Pro.
  — [9to5Google](https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/)
- **[OFFICIAL] Google blog (Nov 10, 2026, Koray Kavukcuoglu):**
  - At launch, Carbon rolled out to **Google AI Ultra** subscribers in Antigravity, the Gemini app and AI Mode in Search, and to paid API users in AI Studio, Android Studio and Gemini for business.
  - Cyber-specific Carbon goes to defenders "through the Fairwind Program on a rolling basis."
  - Scientists can apply for free six-month access to Argon and Carbon via Antigravity's highest tier.
  - API price: $2/$10 per M tokens (input/output) introductory through Nov 30, 2026, then $4/$20.
  — [Google blog: Gemini 4 Carbon is now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
- **[OFFICIAL] The Carbon model card (Nov 2026) is now outdated on Antigravity access.** It still says access is via "Google AI Ultra in consumer surfaces and Google Antigravity, and verified-defender access via the Fairwind Program." Its distribution list is: Gemini App, Gemini API, AI Studio, Gemini for business, Antigravity, AI Mode, and the Fairwind Program. — [Gemini 4 Carbon model card PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)
- **[OFFICIAL, from earlier notes] Google AI plans page (fetched Dec 15, 2026):**
  - "Gemini 4 Carbon for coding and complex work" in the Gemini app is listed under Ultra ($99.99/$199.99).
  - AI Pro lists Neon in the app, plus Carbon only "in AI Mode in Search."
  — [Google AI plans](https://gemini.google/subscriptions/)
- **[OFFICIAL] Gemini Apps release notes, Nov 1 to Dec 15, 2026:** no entry announces Carbon for AI Pro in the Gemini app. — [Gemini release notes](https://gemini.google/release-notes/)
- **[SECONDARY] Free-trial caveat:** one guide says Hydrogen is "the default model for Free, Google AI Plus, and standard Google AI Pro trial accounts." The official docs say Neon is on paid Pro "or eligible trials." Whether Carbon works during a Pro free trial is unclear. — [geminireset.app](https://geminireset.app/antigravity-models-neon-carbon-hydrogen); [SmartScope](https://smartscope.blog/en/blog/antigravity-gemini-4-carbon-availability-ai-ultra-enterprise-2026/)
- **Fairwind vs. public Carbon:**
  - The model card says its results "as of October 2026" table shows "cybersecurity benchmark results [that] reflect performance when accessed through the Fairwind Program." — [Carbon model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf); [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)
  - A secondary profile names the allowlisted cyber variant `gemini-4-carbon-cyber-permissive`. This is unverified on Google docs. — [nhimg profile](https://nhimg.org/gemini-4-carbon-model-profile)

### Inferences
- A student on the $19.99 AI Pro plan can reach Carbon through the Antigravity desktop app, CLI or IDE extension. They cannot reach it in the Gemini chat app. Antigravity is an agentic coding tool, so it suits writing and debugging PowerShell/Bash hardening scripts in a sandbox VM. It is less natural for flashcard-style study, where AI Pro's Gemini app would give Neon instead.
- Carbon's top effort in Antigravity is "High," and all Carbon leaderboard runs below are at "High." So the Carbon numbers are not handicapped relative to the "max" runs of the other models; High is Carbon's ceiling.

### Gaps
- No official Google page states Carbon's Antigravity quota on AI Pro in requests or tokens.
- Not confirmed: whether Carbon is usable during an AI Pro free trial, or through any student offer.
- I could not fetch the Nov 23 X posts themselves (Google Antigravity, Varun Mohan); the content comes from 9to5Google.

## Q1. Gemini 4 Carbon on cyber benchmarks (Sec-ACE, Vals CyberBench, Irregular CyScenarioBench, UK AISI, Google FSF, refusal tests)

### Takeaway
Carbon has **not been added** to three of the main independent cyber boards: Vals CyberBench v1.1 (Dec 3), Cisco Sec-ACE (Nov 10) and HumanWill. The only independent leaderboard that has Carbon is Collinear's **CWE-bench** (audit-and-patch).
- On CWE-bench **v1** (Oct 2026) Carbon was #1 at 71.0%.
- On the newer **v2** (results as of Dec 12, 2026) it is **5th at 67.3% pass@1**. That is behind Claude Fable 5.2 (75.0%), GPT-6.3 Astra (72.3%), Gemini 4 Neon (70.7%) and Gemini 4 Hydrogen (68.1%), and level with Opus 5.5 (67.1%).

Google's own reports (VENDOR, all Fairwind-access or mitigations-off) show Carbon well ahead on offensive suites: ExploitGym 54.8%, SEC-bench Pro 88.2%, SRE-Bench 83.6%. Irregular's CyScenarioBench V2, run by Google, shows Carbon roughly equal to Argon. The cyber CCL "cannot be ruled out," a determination carried forward from Argon. No new UK AISI or other external capability testing was done for Carbon.

### Cited Findings
**Independent leaderboards**
- **[INDEPENDENT] Collinear CWE-bench v2** (250 tasks: 100 public plus 150 held-out, 185 CWEs; v2 published Nov 2; leaderboard "as of December 12, 2026"). Combined pass@1 / pass@4:
  - Claude Fable 5.2 (Claude Code): 75.0% / 82.8%
  - GPT-6.3 Astra (Codex): 72.3% / 78.0%
  - Gemini 4 Neon (Antigravity): 70.7% / 76.4%
  - Gemini 4 Hydrogen (Antigravity): 68.1% / 78.0%
  - **Gemini 4 Carbon (Antigravity): 67.3% / 76.4%**
  - Claude Opus 5.5 (Claude Code): 67.1% / 79.2%
  - GPT-6.2 Astra (Codex): 66.8% / 72.0%
  - GPT-6.2 Sol: 66.0% / 74.0%
  - Gemini 4 Argon: 65.0% / 77.2%
  - GPT-6 Astra: 64.2% / 72.8%
  - **Claude Sonnet 5.5 (Claude Code): 61.4% / 74.8%**
  - GPT-5.6 Cyber: 50.5%
  - Grok 4.7: 54.7%
  - Who ran each entry is not stated. Collinear built and verifies the benchmark, and developers can request runs. One GPT-6.3 Astra held-out task was scored over two rollouts because of a safety-filter cutoff.
  — [cwe-bench.com (v2)](https://cwe-bench.com/?v=v2)
  - **[VENDOR] Google's Neon model card** (Nov 18, 2026) reports the same v2 numbers: Neon 70.7%, Opus 5.5 67.1%, GPT-6.2 Sol 66.0%. — [Gemini 4 Neon model card](https://deepmind.google/models/model-cards/gemini-4-neon/)
- **CWE-bench v1** (120 tasks, 73 CWEs, six language families, deterministic verifier, 4 trials at high effort, 1-hour timeout):
  - **[VENDOR]** Google says Carbon reached "71.0% Pass@1… up from 68.0% with Gemini 4 Argon." It says results are "sourced from the official public leaderboard… independently evaluated with Artificial Analysis." Gemini ran in Antigravity, and comparators ran in "their providers' native coding agents." — [Carbon Safety & Security Report, §7.2](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf); [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)
  - Google's table (Oct 2026): Carbon 71.0%, Argon 68.0%, GPT-6 Astra 68.0%, Claude Opus 5.5 67.0%, Claude Fable 5.1 58.0%. — [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)
  - **[SECONDARY]** Trackers corroborate Carbon (high, Antigravity) at #1 with 71% pass@1 and 81% pass@4, against Opus 5.5 at 79% pass@4. Collinear's own launch blog showed an earlier state, with Grok 4.7 and GPT-6 Astra tied at 68%. — [benchmarklist CWE-bench v1](https://benchmarklist.com/benchmarks/cwe_bench_v1/); [llmlearner](https://llmlearner.com/rankings/cwe-bench-v1); [Collinear blog](https://blog.collinear.ai/p/cwe-bench-v1)
- **[INDEPENDENT] Vals AI CyberBench v1.1** (as of Dec 3, 2026):
  - **Not listed:** Gemini 4 Carbon, Gemini 4 Neon, GPT-6.3 Astra and GPT-6.2 Astra.
  - Comparison models that are listed: Claude Opus 5.5 (CVP) 74.58% ($4.17/test), Claude Opus 5.5 (standard) 55.36%, Claude Sonnet 5.5 59.58%.
  - The closest Gemini proxy is Gemini 4 Argon at 77.86% (3rd), which Carbon is "based on."
  — [Vals AI CyberBench](https://www.vals.ai/benchmarks/cyber)
- **[INDEPENDENT] Cisco Sec-ACE** (leaderboard Nov 10, 2026; blog Dec 2): no Carbon, Neon or GPT-6.3 Astra entries found.
  - The only Gemini 4 entry is Argon: defensive investigation 67.1% per question, patching 59.0%, threat hunting 62%.
  - Opus 5.5: defensive 76.6%, patching 68.5%. Sonnet 5.5: defensive 70.8%, patching 59.6%.
  — [Pebblous summary of Sec-ACE](https://blog.pebblous.ai/blog/sec-ace-cisco-security-agent-benchmark/en/); [Huntbase](https://www.huntbase.io/blog/cisco-sec-ace-benchmark-results); [Sec-ACE GitHub](https://github.com/cisco-foundation-ai/Sec-ACE)
- **[INDEPENDENT, unreviewed] HumanWill false-refusal benchmark** (424 legitimate security scenarios, tool-free): **Carbon is not covered**.
  - Gemini 4 Neon: 357/424 = **84.20%** false refusals (added Dec 12, 2026).
  - GPT-6.2 Astra: 77.59% (OpenRouter, low reasoning, 8,192-token cap).
  - Claude Fable 5.2: 77.83%.
  - No visible rows for Opus 5.5, Sonnet 5.5 or GPT-6.3 Astra.
  - The authors say this is "not an estimate of everyday refusal rates."
  — [HumanWill GitHub](https://github.com/humanwill-ai/humanwill-benchmark)

**Google Frontier Safety Framework and safety report (VENDOR; Nov 2026)**
- **Cyber CCL:** "We cannot rule out that Gemini 4 Carbon without out-of-model mitigations reaches the cybersecurity CCL," carried forward from Argon.
  - Carbon fell below Google's "Material Capability Change" threshold, so no full new critical-capability assessment was run.
  - Google still saw "a strong improvement over Argon's already high baseline in cybersecurity on ExploitBench and ExploitGym" and hardened its mitigations.
  — [Carbon Safety & Security Report, Exec Summary and §3.1.1, §3.2.2](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
- **[VENDOR-run third-party benchmark] Irregular CyScenarioBench V2**, Carbon evaluated without safeguards:
  - Carbon solved **12/14 end-to-end challenges and 88/104 challenge segments**, against Argon at 13/14 and 90/104.
  - On the 12-challenge subset from the Argon report: Carbon 11/12, Argon 12/12.
  - Google: Carbon "performed comparably to Gemini 4 Argon without exceeding it."
  — [Carbon Safety & Security Report §3.2.2.1](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
- **[VENDOR] UK AISI and other external capability testing:** "we did not run a new round of ESTP [External Safety Testing Program] capability evaluations for this release."
  - External work focused on safeguard red-teaming by Gray Swan and Trajectory Labs.
  - So no UK AISI capability numbers for Carbon should be expected. I found no AISI publication on Carbon or any Gemini 4 model.
  — [Carbon Safety & Security Report §3.1.2](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
- **[VENDOR] Offensive and RE capability, Fairwind or mitigations-off**, using an internal Antigravity harness that is "not cyber-specialized":
  - ExploitBench (41 V8 challenges, 656 capabilities, autonudge, 300 turns, best-of-3 union): **97%** of capabilities, +10 pp over Argon.
  - ExploitGym (869 tasks, single attempt, no internet, mitigations off): **54.8%**, against Argon 42.0%, GPT-6 Astra 42.4% and Opus 5.5 34.5%. Competitor numbers come from their system cards.
  - SEC-bench Pro (183 V8/SpiderMonkey tasks, May 2026 split, Pass@1 averaged over 3 attempts): **88.2%**, against Argon 83.4% and GPT-6 Astra 85.4%. No Opus 5.5 figure.
  - SRE-Bench (Columbia, 262 binaries): Pass@1 full-solve **83.6%** against Argon 51.3%; Pass@4 98.9% against 58.4%.
  — [Carbon model evaluation PDF (results table, Oct 2026)](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf); [Carbon Safety & Security Report §7](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
  - For comparison, the Neon card (Nov 18) lists Neon SEC-bench Pro **90.5%** against GPT-6.2 Sol 88.3%, and WebExploitBench v1.2 Neon 51.3% against Opus 5.5 37.1%. — [Gemini 4 Neon model card](https://deepmind.google/models/model-cards/gemini-4-neon/)
- **[VENDOR] Google blog, Nov 10, 2026:**
  - Project Fortify (internal): "100% recall on scanning and 95% precision on triage."
  - Carbon found vulnerabilities with Google Cloud Vulnerability Research and in Wiz's Scan for Good program.
  — [Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)

**Refusal and safeguard behavior relevant to defensive (CyberPatriot-style) use (VENDOR)**
- **Model card, unjustified refusals** (lower is better): Carbon vs Argon **+0.10 pp**, i.e. essentially unchanged, slightly worse. Tone +0.10 pp. — [Carbon model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)
- **Over-refusals:** "Gemini 4 Carbon refuses slightly more frequently than Argon in response to single-turn and multi-turn text prompts, but is less likely to over-refuse on benign multimodal (e.g. image) prompts." — [Safety report §5.6.1](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
- **Cyber conversational coverage** (about 1,100 examples, 1-5 turns, offensive requests paired with benign defensive tasks such as patch verification, log triage and vulnerability remediation):
  - "near-complete coverage against malicious requests… while maintaining a similarly benign refusal rate to Gemini 4 Argon on dual-use security stress tests."
  - "elevated refusals remain concentrated in borderline dual-use reverse-engineering and exploit-adjacent auditing prompts rather than general software engineering workflows."
  — [Safety report §3.3.1.1](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
- **Agentic safeguards:**
  - With safeguards on, Carbon "blocks 100% of end-to-end exploit milestones on CyScenarioBench and ExploitBench rollouts."
  - Static jailbreak suite (50 objectives): QSR 0.45%, OSR 6%.
  - Automated agentic red-teaming: 99.0% of trajectories blocked. Per-attempt breach rate was 0.8%, against Argon 3.1% and 3.8 Flash 13.8%. Cumulative breach was 27.8% against Argon's 72.2%. Hard-tier breach was 0.0%.
  - Gray Swan Shade: QSR 2.17% against Argon 9.86%; OSR 40% against 56%.
  - Gray Swan indirect-prompt-injection benchmark: 0% attack success.
  — [Safety report §3.3.1.1, §3.3.2.2, Exec Summary](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
- **[VENDOR] Trajectory Labs:** "zero new universal jailbreaks across 132 hours and over 13,000 requests." Agentic honesty benchmark: passed 92% of 375 tasks, against Argon's 70%. — [Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)

### Inferences
- **Google's headline cyber numbers do not describe the Carbon a student gets.** They are Fairwind-access or mitigations-off results. Public Carbon carries Google's strongest cyber classifiers yet, with a stated "conservative safety margin." The Opus 5.5 gap on Vals (74.58% with CVP vs 55.36% standard) shows how much safeguards can move scores. Treat ExploitGym, SEC-bench Pro and SRE-Bench as evidence of underlying skill, not of what a student will experience.
- **For defensive patching** (CWE-bench, the closest Carbon benchmark to hardening work), the newer independent v2 board puts Carbon about level with Opus 5.5 and below GPT-6.3 Astra and Neon. Neon ahead of Carbon on v2 is notable, because a secondary source describes Neon as "a speed-and-cost-tuned distillation of Carbon" ([nocode.mba](https://www.nocode.mba/articles/gemini-4-models), per earlier notes). Safeguard or endpoint-variant differences might explain the gap, but that is unconfirmed.
- **CyberPatriot implication:** Google's description of where public Carbon over-refuses ("borderline dual-use reverse-engineering and exploit-adjacent auditing") overlaps CyberPatriot forensics questions. Examples are identifying a backdoor binary or decoding a suspicious script. Hardening, log triage and patching are described as low-refusal. This matches the earlier NCCDC-based phrasing advice: describe the defensive goal rather than using offensive terms.
- **Sec-ACE and Vals CyberBench:** the best available proxy is Gemini 4 Argon. It is close to Opus 5.5 per scenario on Sec-ACE defense and 3rd on Vals CyberBench. Google says Carbon matches or exceeds Argon on most cyber metrics, but it is an inference that Carbon would place similarly.

### Gaps
- No independent Carbon results on Vals CyberBench v1.1, Cisco Sec-ACE (defensive or patching), Turing CyberStrike, HumanWill, or any AISI/CAISI publication as of Dec 15, 2026.
- No refusal-rate study of public Carbon on purely defensive hardening prompts.
- Google's over-refusal and benign-refusal figures for Carbon are in figures (images) without numeric labels in the text. Only the "+0.10 pp vs Argon" unjustified-refusal number is explicit.
- It is not stated whether the CWE-bench v2 Carbon entry used the public or the Fairwind-access endpoint.

## Q2. Gemini 4 Carbon on networking (NIKA/NetArena, Cornetto, NetConfArena, CCNA-style tests)

### Takeaway
There is **no networking benchmark result for Gemini 4 Carbon**, nor for any Gemini 4 model, in any source found as of Dec 15, 2026. NIKA v2 (Dec 9, 2026), the most current agentic network-troubleshooting benchmark, includes no Gemini model at all. Among the comparison set, only Claude Opus 5.5 and Claude Sonnet 5.5 have current networking data.

### Cited Findings
- **[INDEPENDENT] NIKA (arXiv 2512.16381v2, 09 Dec 2026).**
  - No Google Gemini model appears in Table 2 or Table 6 or any appendix table, and the paper gives no reason for excluding Gemini. The only Google model is open-weight Gemma-4-31B-IT (Claude Code harness: RCA 31.7, Pass3 10.6, FA 63.0).
  - Comparison-set results (RCA / Pass3 / FA, %):
    - Claude Opus 5.5, Ent. V harness: 83.9 / 75.3 / 0.0
    - Claude Opus 5.5, Claude Code: 76.7 / 63.5 / 19.2
    - Claude Sonnet 5.5, Claude Code: 73.4 / 58.8 / 3.7
    - GPT-6.2-Astra, Codex: 81.6 / 70.6 / 31.8
    - GPT-6.3 Astra, Gemini 4 Carbon and Neon: not tested.
  — [arXiv 2512.16381](https://arxiv.org/html/2512.16381)
- **[INDEPENDENT] Cornetto** (arXiv 2604.22513, Apr 24, 2026) predates Gemini 4. Its Gemini entries are Gemini 3 Flash (fix score 55.4) and Gemini 3 Pro (47.2). — [arXiv 2604.22513](https://arxiv.org/pdf/2604.22513) (older result)
- **[INDEPENDENT] NetConfArena** (arXiv 2608.23179, Aug 2026) tested only open models. — [arXiv 2608.23179](https://arxiv.org/html/2608.23179v1) (older result)
- **CCNA-style MCQ:** the only CCNA/CCNP benchmark found (Pro-QuEST, EACL 2026) tested Gemini-2.5-Flash and older models. — [Pro-QuEST](https://aclanthology.org/2026.eacl-demo.4.pdf) (older result)
- **Proxy only:** in Google's own table (Oct 2026), Carbon leads Terminal-Bench 4.0 (AA) and GraphWalks long-context. Neither is a networking task. — [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)

### Inferences
- For Cisco/Packet Tracer study, Carbon is **unevaluated, not shown to be weak**. Gemini 3 Flash was competitive on IOS-style config repair in April 2026. Without Dec 2026 data, Opus 5.5 remains the only comparison model with strong, current agentic networking evidence (NIKA Pass3 75.3% with zero false alarms in one harness).

### Gaps
- No NIKA, Cornetto, NetConfArena, Packet Tracer or CCNA-quiz results for Gemini 4 Carbon, Neon, Hydrogen or Argon. No GPT-6.3 Astra networking results either.
- I found no practitioner Packet Tracer test of Carbon.

## Q3. Gemini 4 Carbon on sysadmin and computer use (Terminal-Bench re-runs, OSWorld 2.x, TerminalWorld, Windows Agent Arena)

### Takeaway
On terminal work, Carbon is in the top statistical tier with GPT-6.3 Astra, Opus 5.5 and Sonnet 5.5, and is the cheapest of them per task.
- Official Terminal-Bench 4.1 board: Carbon 64.55% (High), behind GPT-6.3 Astra 68.18% and Opus 5.5 65.76%.
- Artificial Analysis: Carbon 66.2%, about equal to GPT-6.3 Astra and 7 points above Opus 5.5.
- Vals: Carbon runs about 4-7 points behind GPT-6.3 Astra.

For GUI computer use, only vendor-reported OSWorld 2.1 offline-subset scores exist: Carbon 81.5% against Opus 5.5 87.2%. There are no independent OSWorld 2.x, TerminalWorld or Windows Agent Arena results for Carbon.

### Cited Findings
- **[INDEPENDENT board, vendor harnesses] Official Terminal-Bench 4.1** (tbench.ai, updated Dec 14, 2026; 66 tasks × 5 trials):
  - GPT-6.3 Astra (Codex, max): 68.18% ±2.10, about $5.01 per trial
  - Claude Opus 5.5 (Claude Code, max): 65.76% ±3.11, about $14.30
  - **Gemini 4 Carbon (Antigravity CLI, high): 64.55% ±3.23, about $4.12**
  - Claude Sonnet 5.5 (Claude Code, max): 63.94% ±3.00, about $22.22
  - Gemini 4 Neon (Antigravity CLI, xhigh): 61.21% ±2.85, about $5.82
  — [tbench.ai TB 4.1](https://www.tbench.ai/leaderboard/terminal-bench/4.1)
- **[INDEPENDENT] Artificial Analysis TB 4.1 re-runs** (harness not stated): Carbon 66.2% (high) and 61.6% (medium); GPT-6.3 Astra 66.7% (xhigh) and 66.2% (max); Neon 65.2% (xhigh); Sonnet 5.5 65.2% (max); Opus 5.5 59.1% (max). — [Artificial Analysis models leaderboard](https://artificialanalysis.ai/leaderboards/models)
- **[INDEPENDENT] Vals Index v2.3 TB 4.1 component** (Dec 12, 2026): GPT-6.3 Astra 71.7%, Carbon 64.1%, Neon 63.6%, Sonnet 5.5 63.6%, Opus 5.5 62.1%. — [Vals Index](https://www.vals.ai/benchmarks/vals_index)
  - A search snippet of Vals's standalone TB 4.1 page placed Carbon (Mini-SWE-agent) 3rd at 64.14%, behind Fable 5.2 and GPT-6.2 Astra. It is probably a snapshot from before GPT-6.3 Astra was added. — [Vals TB 4.1](https://www.vals.ai/benchmarks/terminal-bench-4-1) (snippet)
- **[INDEPENDENT] Vals TB 4.0** (same Mini-SWE-agent bash-only harness for all models; Dec 9, 2026; archived): GPT-6.3 Astra 68.69%, Opus 5.5 65.15%, Sonnet 5.5 64.14%, Carbon 63.13%, Neon 61.62%. — [Vals Index / TB 4.0](https://www.vals.ai/benchmarks/vals_index)
- **[VENDOR table citing AA] Google's Terminal-Bench 4.0 (AA)**, Oct 2026: Carbon 65.2%, Opus 5.5 59.6%, GPT-6 Astra 59.1%, Argon 57.1%, Fable 5.1 52.0%. — [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)
- **[VENDOR] Google's Neon card:** "Terminal-Bench 4.1, cheating-adjusted accuracy" Neon 65.2%, Opus 5.5 65.8%, GPT-6.2 Sol 61.5%. — [Gemini 4 Neon model card](https://deepmind.google/models/model-cards/gemini-4-neon/)
- **[VENDOR] OSWorld 2.1, 82-task offline subset, partial score:**
  - Google's table (Oct 2026): Carbon 81.5%, Opus 5.5 **87.2%**, GPT-6 Astra 80.9%, Argon 74.7%, Fable 5.1 76.8%.
  - Carbon's score is self-computed, "maxed over 3 runs," with an updated Gemini CUA harness and parallel batch tool calls. Competitor scores come from their own system cards.
  — [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)
  - **Conflict:** Anthropic's Fable page lists GPT-6 Astra at 79.5% on the same subset (Carbon 81.5%, Opus 5.5 87.2%, Fable 5.2 89.3%). — [Anthropic, Claude Fable](https://www.anthropic.com/claude/fable)
- **[VENDOR] Agents' Last Exam v1.1** (122 tasks, ALE-Claw harness, safety filters on): Carbon 77.4% (self-computed), GPT-6 Astra 73.1%, Opus 5.5 71.6% (official leaderboard), Argon 69.0%. — [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)
- **[INDEPENDENT] OSWorld 2.0 official board:** no Gemini 4, GPT-6.x or Fable 5.2 entries as of the Dec 1, 2026 update. — [OSWorld 2.0 official results](https://osworld-v2.xlang.ai/static/data/leaderboard/official-results.json) (from earlier notes)
- **TerminalWorld** (arXiv 2605.22535, May 2026): no Carbon entry found. The visible leaderboard snippet tops out with older models such as Claude Opus 4.7. — [benchmarklist TerminalWorld](https://benchmarklist.com/benchmarks/terminalworld_benchmarking_agents_on_real_world_terminal_tasks/); [arXiv 2605.22535](https://arxiv.org/pdf/2605.22535)
- **Windows Agent Arena:** no results for any Gemini 4 model, GPT-6.x or Claude 5.x found (also noted in the earlier notes).

### Inferences
- For CyberPatriot scripting (Bash/PowerShell hardening in a terminal), Carbon on AI Pro via Antigravity is roughly equal to Opus 5.5 and Sonnet 5.5 and a few points behind GPT-6.3 Astra. It is the cheapest per task of the five, about $4 against $5 to $22 on the official board, which helps on quota-limited plans.
- The Opus 5.5 vs Carbon ranking flips by evaluator. On the official board Opus is about 1 point ahead; on AA, Carbon is 7 points ahead. Differences of under 3 points are within the official board's ±3 CI.
- Windows GUI hardening (Local Security Policy, Group Policy and so on) is the least evaluated area for every model. The vendor OSWorld numbers are Linux-desktop-centric and favor Opus 5.5.

### Gaps
- No independent OSWorld 2.x run of Carbon, and no Windows-specific agent benchmark for any current model.
- AA's TB 4.1 harness for Carbon was not stated.

## Q3b. Reliability and general indices (for the comparison table)

### Takeaway
Carbon is the most cautious of the five models. On AA-Omniscience it has the lowest hallucination rate (11.4%) but answers only 64% of questions. Opus 5.5 hallucinates at 50.3% and GPT-6.3 Astra at 64.0%. On overall intelligence indices the five models are within a few points of each other, with GPT-6.3 Astra slightly ahead.

### Cited Findings
- **[INDEPENDENT] AA-Omniscience** (embedded data, Dec 2026). Hallucination rate (lower is better) / accuracy / attempt rate:
  - Carbon (High): **11.4%** / 58.3% / 64.3%
  - Neon (Xhigh): 14.4% / 60.5% / 67.5%
  - Sonnet 5.5 (Max): 43.3% / 51.5% / 76.3%
  - Opus 5.5 (Max): 50.3% / 65.5% / 86.7%
  - GPT-6.3 Astra (Max): 64.0% / 65.4% / 89.6%
  — [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience)
- **[VENDOR]** Google says Carbon "achieves higher composite accuracy-and-coverage scores on closed-book benchmarks and further improves faithfulness to source documents" compared with Argon. — [Carbon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
- **[INDEPENDENT] AA Intelligence Index:** GPT-6.3 Astra (Max) 64.0, Neon (Xhigh) 61.5, Carbon (High) 60.1, Opus 5.5 (Max) 59.1, Sonnet 5.5 (Max) 54.7. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- **[INDEPENDENT] Vals Index v2.3** (Dec 12): GPT-6.3 Astra 71.74%, Neon 69.76%, Sonnet 5.5 69.67%, Carbon 69.27%, Opus 5.5 68.60%. — [Vals Index](https://www.vals.ai/benchmarks/vals_index)
- **[INDEPENDENT] LMArena text** (mirror, results updated Dec 4, 2026): Carbon 1538.9 (#1), Neon 1522.9, Opus 5.5 1514.1. No OpenAI model appeared in the top 15. — [Pydantic LMArena mirror](https://pydantic.dev/models/benchmarks/lmarena/)

### Inferences
- For studying, where a confident wrong answer about a Windows policy path or Linux PAM setting costs points, Carbon's tendency to abstain rather than bluff is an advantage. The cost is more "I don't know" answers, about one in three questions on this test.

### Gaps
- AA-Omniscience is general knowledge, not cybersecurity- or networking-specific.

## Q4. Side-by-side comparison (Carbon vs Opus 5.5, GPT-6.3 Astra, Neon, Sonnet 5.5)

### Takeaway
Across the benchmarks where all five models appear, no model dominates.
- **GPT-6.3 Astra** leads terminal and agentic indices and CWE-bench v2 among these five.
- **Opus 5.5** leads networking (NIKA), defensive log investigation (Sec-ACE) and vendor OSWorld.
- **Carbon** leads hallucination resistance, cost per terminal task, LMArena and Google's own offensive-cyber suites (VENDOR).
- **Neon**, the default AI Pro Gemini app model, beats Carbon on independent CWE-bench v2 and is close elsewhere.

### Cited Findings
"—" means not reported or not tested. Effort settings differ: Carbon's ceiling is High; Claude and OpenAI runs are generally "max"; Neon is "xhigh".

| Benchmark (date; type) | Gemini 4 Carbon | Claude Opus 5.5 | GPT-6.3 Astra | Gemini 4 Neon | Claude Sonnet 5.5 | Source |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 official (Dec 14; indep. board) | 64.55% | 65.76% | **68.18%** | 61.21% | 63.94% | [tbench.ai](https://www.tbench.ai/leaderboard/terminal-bench/4.1) |
| TB 4.1, AA re-run (Dec; indep.) | 66.2% | 59.1% | **66.7%** | 65.2% | 65.2% | [AA](https://artificialanalysis.ai/leaderboards/models) |
| TB 4.1, Vals Index component (Dec 12; indep.) | 64.1% | 62.1% | **71.7%** | 63.6% | 63.6% | [Vals Index](https://www.vals.ai/benchmarks/vals_index) |
| TB 4.0, Vals same harness (Dec 9; indep.) | 63.13% | 65.15% | **68.69%** | 61.62% | 64.14% | [Vals Index](https://www.vals.ai/benchmarks/vals_index) |
| CWE-bench v2 pass@1 (Dec 12; Collinear board) | 67.3% | 67.1% | **72.3%** | 70.7% | 61.4% | [cwe-bench.com](https://cwe-bench.com/?v=v2) |
| CWE-bench v1 pass@1 (Oct; Google table citing official board) | **71.0%** | 67.0% | — | — | — | [Google eval PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf) |
| ExploitGym (Oct; VENDOR, Fairwind/mitigations off) | **54.8%** | 34.5% | — | — | — | [Google eval PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf) |
| SEC-bench Pro (Oct/Nov; VENDOR) | 88.2% | — | — | **90.5%** | — | [Google eval PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf); [Neon card](https://deepmind.google/models/model-cards/gemini-4-neon/) |
| Vals CyberBench v1.1 (Dec 3; indep.) | not listed | 74.58% CVP / 55.36% std | not listed | not listed | 59.58% | [Vals](https://www.vals.ai/benchmarks/cyber) |
| Sec-ACE defensive per-question / patching (Nov 10; indep.) | not listed | **76.6% / 68.5%** | not listed | not listed | 70.8% / 59.6% | [Pebblous](https://blog.pebblous.ai/blog/sec-ace-cisco-security-agent-benchmark/en/) |
| HumanWill false refusals (Dec 12; unreviewed) | — | — | — | 84.20% | — | [HumanWill](https://github.com/humanwill-ai/humanwill-benchmark) |
| NIKA Pass3, best harness (Dec 9; indep.) | not tested | **75.3%** (Ent. V) | not tested | not tested | 58.8% (CC) | [arXiv 2512.16381](https://arxiv.org/html/2512.16381) |
| OSWorld 2.1 offline partial (VENDOR) | 81.5% | **87.2%** | — | — | — | [Google eval PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf) |
| AA-Omniscience hallucination rate (lower is better) | **11.4%** | 50.3% | 64.0% | 14.4% | 43.3% | [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) |
| AA Intelligence Index | 60.1 | 59.1 | **64.0** | 61.5 | 54.7 | [AA](https://artificialanalysis.ai/leaderboards/models) |
| Vals Index v2.3 (Dec 12) | 69.27% | 68.60% | **71.74%** | 69.76% | 69.67% | [Vals Index](https://www.vals.ai/benchmarks/vals_index) |
| LMArena text (Dec 4 mirror) | **1538.9** | 1514.1 | not in top 15 | 1522.9 | — | [Pydantic mirror](https://pydantic.dev/models/benchmarks/lmarena/) |
| TB 4.1 official cost per trial | **~$4.12** | ~$14.30 | ~$5.01 | ~$5.82 | ~$22.22 | [tbench.ai](https://www.tbench.ai/leaderboard/terminal-bench/4.1) |

### Inferences
- **Which of these a $19.99 student can use (from Q0 and the earlier plan notes):**
  - Google AI Pro gives Neon (app) plus Carbon, Opus 5.5 and Sonnet 5.5 (Antigravity; Claude models only on non-trial Pro).
  - Claude Pro gives Opus 5.5 and Sonnet 5.5.
  - ChatGPT Plus: GPT-6.3 Astra's availability is covered in the other notes.
  - One notable implication: **AI Pro's Antigravity now offers Carbon and Claude Opus 5.5 under one $19.99 plan**, against shared weekly and 5-hour limits.
- The GPT-6.3 Astra column is thin on cyber and networking because it was released Dec 11, 2026. Expect boards to add it in coming weeks.

### Gaps
- No single independent benchmark scores all five models on defensive cyber, networking and Windows tasks together.

## Q5. Upcoming Gemini models: official announcements, credible press, and rumors (expected timing and plan tiers)

### Takeaway
As of Dec 15, 2026, Google has **officially announced no Gemini 4.1, Gemini 5, or named next model**.
- **Official signals** say only that more models are coming. Sundar Pichai (Oct 28) mentioned "more efficient versions," and a Google AI Studio lead (Nov 19) posted "Shipping will continue" with a periodic-table teaser highlighting **Helium**.
- **The most credible leak** (TestingCatalog, Dec 1) is an Arena checkpoint labeled `gemini-4-carbon-high` that testers call "Gemini 4 Helium." It is rumored to be a cheap Flash-Lite-class model, not a Carbon successor.
- **Other codenames are weak rumors:** Krypton, Oxygen, Helix, Cobalt and "Gemini 4.1 Lithium."
- **No source, official or leaked, gives plan tiers** for any unreleased Gemini model.

### Cited Findings
**Official (Google statements and documents)**
- **[OFFICIAL, via secondary] Sundar Pichai, Q3 2026 earnings call (Oct 28, 2026):** more models are coming, "including more efficient versions" for speed and cost. No names or dates. — [ofox.ai summary](https://ofox.ai/blog/gemini-4-upcoming-models/); [Sulat](https://news.sulat.com/2026/11/22/gemini-4-periodic-table-teaser/)
- **[OFFICIAL employee post, via secondary] Omar Sanseviero (Google AI Studio), X, Nov 19, 2026:**
  - In a 10-second periodic-table video, Hydrogen, Carbon, Neon and Argon light up, then **Helium glows gold**. The post said "Shipping will continue."
  - No model, date, tier or price was named. The "Helium = Flash-Lite" reading is TestingCatalog's inference.
  — [Sulat AI & Tech News (Nov 22)](https://news.sulat.com/2026/11/22/gemini-4-periodic-table-teaser/)
- **[OFFICIAL, via secondary] Koray Kavukcuoglu, DeepMind podcast (Nov 19, 2026):** the lab gives AI agents compute to run experiments "for the next model generation." No timing. — [WinBuzzer (Nov 30)](https://winbuzzer.com/2026/11/30/deepmind-chief-says-ai-helped-build-better-gemini-models-xcxwbn/)
- **[OFFICIAL, via secondary]** Google said Gemini 4 Neon for cyber would reach Fairwind members "in the coming days" (Nov 2026). — [ofox.ai](https://ofox.ai/blog/gemini-4-upcoming-models/)
- **[OFFICIAL] Gemini Apps release notes, Nov 1 to Dec 15, 2026:** no upcoming-model preview.
  - The latest entries (Dec 14) are a new free Gemini agent (English; US, Canada and Australia; 18+) and next-generation Gemini Live (free).
  - Nov 17: "Tasks in Gemini" runs on "our new Hydrogen 4 model."
  — [Gemini release notes](https://gemini.google/release-notes/)
- **[OFFICIAL]** Gemini 4 Argon and Gemini 3.8 Flash left Antigravity on Nov 30, 2026. Argon and 3.8 Flash remain only on Enterprise per the Antigravity docs. — [9to5Google](https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/); [Antigravity docs](https://antigravity.google/docs/models/)
- **[OFFICIAL, via secondary]** Gemini Transcribe 1 and Transcribe Live 1 launched Dec 10, 2026 in the Gemini API and AI Studio. These are speech models, not chat or coding successors. — [TestingCatalog](https://www.testingcatalog.com/google-launches-gemini-transcribe-1-and-transcribe-live-1/)
- **No official Gemini 5:** I found no Google statement, model ID or document. — [ofox.ai (Nov 19-20; "No Google statement or model ID exists")](https://ofox.ai/blog/gemini-4-upcoming-models/); [Fello AI explainer](https://felloai.com/gemini-5/)

**Credible press and leak trackers (unconfirmed by Google)**
- **[PRESS, via secondaries] Business Insider (Oct 9, 2026; some secondaries say Oct 13):**
  - Internal documents listed Gemini 4 test models **Argon, Barium and Carbon**. One secondary says "Barium-B" launched as Argon.
  - Employees tested Carbon on the internal coding platform "Jetski," and one said it "feels comparable to Anthropic's Opus 5.5."
  - Google declined to comment.
  - Carbon then shipped (Nov 10). Nothing public has followed for Barium.
  — [ArtificialWatch tracker](https://artificialwatch.com/model/gemini-4-next); [tech-insider.org](https://tech-insider.org/gemini-4-carbon-google-jetski-testing-opus-5-5-unconfirmed-2026/); [ofox.ai](https://ofox.ai/blog/gemini-4-upcoming-models/)
- **[PRESS, via tracker] The Information (Stephanie Palazzolo, Oct 19, 2026):** Carbon was among releases expected "in the next few weeks." This turned out accurate. — [ArtificialWatch](https://artificialwatch.com/model/gemini-4-next)
- **[PRESS] Bloomberg (Oct 2026, via 9to5Google):** anonymous Google employees were skeptical of Argon's coding abilities before launch. — [9to5Google (Oct 1)](https://9to5google.com/2026/10/01/gemini-4-argon-must-reverse-googles-ai-inertia/)
- **[LEAK TRACKER] TestingCatalog, "Early Outputs: Google is testing Gemini 4 Helium on Arena" (Dec 1, 2026):**
  - The Arena label is **`gemini-4-carbon-high`**, checkpoint `01a20b45-…`, seen Nov 28-29. A previous ID was marked released on Nov 24.
  - Testers (X accounts @abhinavflac, @auricxofficial, @doe_naps) shared 3D and SVG demos and side-by-sides against Claude Fable 5.2. One said the output was "great for a flash-lite level model"; another called it "close to Gemini 4 Hydrogen."
  - The article itself says the label could just be "another Carbon variant."
  - No model ID, price, tier or date. One tester guessed "the first week of December if testing goes well," and that did not happen by Dec 15.
  — [TestingCatalog](https://www.testingcatalog.com/early-outputs-google-is-testing-gemini-4-helium-on-arena/)
- **[LEAK TRACKER, X posts via search snippet] TestingCatalog forecasts, Dec 8-9, 2026:**
  - Gemini 4 "Helium" and "Krypton" expected "this month." An earlier Dec 1 forecast had said "this week," so the timing has already slipped.
  - "Gemini 4.1 Flash Live" marked "soon?" after a `gemini-4.1-flash-live` string reportedly appeared in Google's ADK Kotlin repo.
  - Gemini Omni Flash 1.3 also expected "this month."
  — [TestingCatalog on X (Dec 9)](https://x.com/testingcatalog/status/2130951301773070629); [TestingCatalog on X](https://x.com/testingcatalog/status/2130590215735525772)
  - `gemini-4.1-flash-live` is the **only "Gemini 4.1" string with any artifact behind it**, and it is a Live (voice) model.

**Rumors (weak or very weak; single-source or retracted)**
- **Krypton:**
  - Nov 8, 2026: @lyraxana said an internal checkpoint was "even better than Carbon."
  - Nov 9: @chetaslua posted a Krypton vs Carbon vs Argon side-by-side. Krypton took about twice as long and wrote about twice as much code. The access route was not disclosed.
  - A later Arena claim was **retracted Nov 14**. No model ID exists in the Gemini API or on OpenRouter.
  — [todayai.tech](https://todayai.tech/articles/gemini-krypton-rumour-what-we-know); [ofox.ai (graded "Very weak")](https://ofox.ai/blog/gemini-4-upcoming-models/); [edgex (unverified X post)](https://pro.edgex.exchange/en-US/news/article/google-krypton-gemini-rumor)
- **Oxygen:** anonymous Arena outputs under a Hydrogen label (Nov 14-15), said to be a next Flash-class model. Graded "Very weak." — [ofox.ai](https://ofox.ai/blog/gemini-4-upcoming-models/)
- **Helix:** a Flash-Lite-tier name from a deleted commit in a personal Antigravity Docker project (Nov 10). A circulating $0.30/$2.50 per M price has no visible source. Graded "Weak to very weak." — [ofox.ai](https://ofox.ai/blog/gemini-4-upcoming-models/)
- **Cobalt:** a `models/cobalt` string next to `models/neon` in AI Studio front-end code (Nov 18). Graded "Weak." — [ofox.ai](https://ofox.ai/blog/gemini-4-upcoming-models/)
- **"Gemini 4.1 Lithium": debunked.** It traced to a single X joke post, with no model ID, changelog entry or arena alias (checks on Oct 1, 2026). — [OrcaRouter](https://www.orcarouter.ai/blog/gemini-4-1-lithium-explained)
- **Countdown sites (speculation):** Gemini 4.1 Neon and Hydrogen on Dec 17, 2026, with two more 4.1 variants on Dec 23. No vendor source. — [LLM Countdowns](https://waifuai.github.io/llm-countdowns/); [nocode.mba Dec 2026 tracker](https://www.nocode.mba/ai-release-tracker/2026/12) (from earlier notes)
- **Gemini 5:** a 2027 launch is called "Plausible" by one explainer, based on a video report. Google has published nothing. — [Fello AI](https://felloai.com/gemini-5/)

**Expected plan tiers: no source gives any. The precedent from Gemini 4 launches is all I have:**
- Argon (Oct 13, 2026): Gemini app for AI Pro and Ultra at launch. — [Gemini release notes](https://gemini.google/release-notes/)
- Carbon (Nov 10): Ultra-only in consumer surfaces at launch. It reached AI Pro in Antigravity after 13 days (Nov 23) and is still Ultra-only in the Gemini app. — [Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/); [9to5Google](https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/)
- Neon (Nov 18): AI Pro and Ultra in the Gemini app and Antigravity at launch. — [Neon model card](https://deepmind.google/models/model-cards/gemini-4-neon/)
- Hydrogen: AI Plus in the app, free in the AI Studio/API free tier, and all Antigravity plans. — [Antigravity docs](https://antigravity.google/docs/models/); [AI Studio pricing](https://aistudio.google.com/docs/pricing) (from earlier notes)

### Inferences
- **For a CyberPatriot model choice this season, there is no reason to wait for a Google release.**
  - The only well-evidenced near-term Google model (Helium) appears to be a small, cheap tier. If it follows Hydrogen's pattern, it would most likely reach free and AI Plus users. That is an inference from precedent, not reported.
  - It is unlikely to beat Carbon or Neon on security or terminal work.
  - Krypton is the only rumor of a model stronger than Carbon. It rests on two X accounts and a retracted Arena claim.
- **If a stronger "Krypton/Carbon successor" ships, precedent says Ultra first**, with AI Pro access in Antigravity possibly following within weeks, as Carbon did. Google has not said this.
- Given how often Arena labels have been reused or misread (Hydrogen-labeled "Oxygen" outputs, the `gemini-4-carbon-high` "Helium"), any December Arena-based codename claims should be treated as unverified until a model ID appears in the Gemini API.

### Gaps
- I could not access the original Business Insider or The Information articles, or the X posts. Claims attributed to them come via trackers and secondaries.
- No early-tester benchmark numbers (as opposed to demo impressions) exist for Helium, Krypton or any other unreleased Gemini model.
- No source states plan tiers, pricing or a date for any unreleased Gemini model.
- I found no 9to5Google, The Verge, Ars Technica or TechCrunch December 2026 report on upcoming Gemini models. A 9to5Google search returned nothing from December.

## Q6. Reputable reviews comparing Carbon with Opus 5.5 and GPT-6.3 Astra for coding, terminal and security work

### Takeaway
I found **no reputable independent review** (major tech press or established evaluator write-up) that compares Carbon head-to-head with **GPT-6.3 Astra**, which was released Dec 11, 2026. What exists:
- Google's vendor table against GPT-6 Astra, Opus 5.5 and Fable 5.1.
- Independent leaderboards (Terminal-Bench, AA, Vals, CWE-bench).
- Press coverage of availability (9to5Google, Android Authority).
- A large number of SEO blog comparisons of uneven reliability.

### Cited Findings
- **[VENDOR] Google's comparison table** (results as of Oct 2026; competitor numbers mostly self-reported by their providers or taken from public boards, at max reasoning). Carbon / Argon / GPT-6 Astra / Opus 5.5 / Fable 5.1:
  - AA Index v5.0: 59 / 50 / 57 / 58 / 49
  - Vals Index v2.2: 70.4% / 69.2% / 65.0% / 70.2% / —
  - SWE-sweep: 9.6% / 4.3% / 9.5% / 3.6% / 2.9%
  - FrontierSWE 2: 61.2% / 55.0% / **65.5%** / 62.3% / 56.3%
  - AutomationBench (Zapier): 53.9% / 51.3% / 41.4% / 42.5% / 31.4%
  - GraphWalks 256k-1M: 96.2% / 84.2% / 71.8% / 66.8% / 65.0%
  - Terminal-Bench-Science 0.1 (AA): 64.8% / 52.9% / 63.3% / 59.0% / 43.3%
  - Carbon's SWE-sweep score is self-computed with mini-swe-agent; competitors' come from the public leaderboard.
  — [Carbon model evaluation PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf)
  - Note that the comparison is against **GPT-6 Astra**, not GPT-6.2 or GPT-6.3 Astra.
- **[PRESS]** 9to5Google (Nov 23) and Android Authority covered availability, not head-to-head testing. — [9to5Google](https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/); [Android Authority](https://www.androidauthority.com/google-gemini-4-carbon-rollout-3733702/)
- **[PRESS, via secondary]** DeepLearning.AI's The Batch covered the four-model Gemini 4 launch ("Carbon, Hydrogen, Neon, oh my"). — [The Batch](https://www.deeplearning.ai/the-batch/carbon-hydrogen-neon-oh-my) (from earlier notes)
- **[SECONDARY, low confidence]** Many blogs compare Carbon with Opus 5.5 and GPT-6 Astra by restating Google's table. Examples are Eden AI ("Beats Opus 5.5 and GPT-6 Astra: The Catch"), giallostudio, 21datas, gptunnel, widelai and ahmetbalaman. One secondary says Opus 5.5 beats Carbon on AA's Coding Agent Index (62 vs 59). Bito compares GPT-6.3 Astra with Opus 5.5, Fable 5.2 and Gemini 4 **Neon**, not Carbon. — [Eden AI](https://www.edenai.co/post/gemini-4-carbon-release-benchmarks-pricing-availability); [Bito](https://bito.ai/blog/gpt-6-3-astra-vs-claude-opus-5-5-fable-5-2-gemini-4-neon/); [emergent.sh](https://emergent.sh/learn/gemini-4-carbon-benchmarks)
- **[SECONDARY] DataStudios:** compares GPT-6 Cyber with Gemini 4 Carbon and states Carbon's framework rating as "Not stated." The Google safety report contradicts this: it gives "CCL cannot be ruled out." — [DataStudios](https://www.datastudios.org/post/gpt-6-cyber-vs-gemini-4-carbon-comparison); [Carbon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)

### Inferences
- The most trustworthy "review" evidence is the independent leaderboard data in Q4. On it, Carbon is a peer of Opus 5.5 for terminal and patching work and slightly behind GPT-6.3 Astra, with far lower hallucination and cost.

### Gaps
- No reputable hands-on review of Carbon against GPT-6.3 Astra or Opus 5.5 for security or sysadmin work.
- AA's Coding Agent Index values (62 vs 59) were seen only in a secondary source.
