# Sysadmin, terminal, OS-operation and general-reasoning benchmarks for frontier AI models (as of Dec 15, 2026)

Scope note: These notes cover terminal/CLI agent benchmarks, computer-use (OS GUI) benchmarks, shell/sysadmin-specific evals, aggregate intelligence leaderboards, hallucination measurements, brief coding context, and whether a ~$20/month subscriber can actually use the configuration that produced each top score. Cybersecurity (CTF, Cybench) and Cisco/networking benchmarks are excluded on purpose because other researchers cover them.

**The current frontier lineup (Dec 2026)**, from the leaderboards below:
- OpenAI: GPT-6.3 Astra (released Dec 11, 2026), plus GPT-6.2 Astra and GPT-6.2 Sol (Nov 17, 2026).
- Anthropic: Claude Fable 5.2 (Nov 9, 2026), Claude Opus 5.5 (Sep 22, 2026) and Claude Sonnet 5.5 (Sep 28, 2026). Mythos 5.2 is gated.
- Google: Gemini 4 Carbon (Oct 28 / GA Nov 10), Gemini 4 Neon (Nov 18) and Gemini 4 Hydrogen (Nov 12). Gemini 4 Argon was released Sep 30 / Oct 13 and is listed as deprecated Dec 15, 2026.
- xAI: Grok 4.7 (Sep 21, 2026).
- Open-weight leaders: Kimi K3.1 Pro (Moonshot) and DeepSeek V4.1 Flash. Several other strong Chinese models, such as Qwen4 Max and GLM-5.4, are API-only.

The release dates come from the [official Terminal-Bench 4.1 leaderboard](https://www.tbench.ai/leaderboard/terminal-bench/4.1), the [Epoch ECI data](https://epoch.ai/data/eci_scores.csv) and [BenchLM](https://benchlm.ai/frontier-ai-models).

---

## Q1. Terminal-Bench (1.x/2.x and successors): who leads in late 2026, with exact scores and harnesses?

### Takeaway
Terminal-Bench 2.0 is archived. The official, current version is **Terminal-Bench 4.1**: 66 long tasks with 5 trials each, updated Dec 14, 2026.

On the official board, **GPT-6.3 Astra (Codex, max effort) is the top single model at 68.2% ±2.1**. Claude Opus 5.5 and Claude Fable 5.2 are tied behind it at 65.8% (Claude Code, max). Gemini 4 Carbon scores 64.6% (Antigravity CLI, high) and Claude Sonnet 5.5 scores 63.9%. A GitHub Copilot multi-model router ("Copilot Fusion") holds the #1 spot overall at 71.2%.

The top four single models sit within roughly 1–2 confidence-interval widths of each other. Rankings shift by harness and by who ran the test (official board vs Vals vs Artificial Analysis). Grok 4.7 trails badly at 38.8%.

### Cited Findings

**The official Terminal-Bench 4.1 leaderboard**
- Source: tbench.ai; the leaderboard was created 2026-11-03 and updated 2026-12-14T21:50 UTC. Each row is 330 trials (66 tasks × 5), and accuracy is shown with a 95% CI half-width. Each entry records the agent harness, the effort setting and the total cost of the run. — [tbench.ai TB 4.1 leaderboard (data embedded in page)](https://www.tbench.ai/leaderboard/terminal-bench/4.1)

| Rank | Agent harness | Model | Effort | Accuracy | Total run cost (≈ per trial) |
|---|---|---|---|---|---|
| 1 | GitHub Copilot | Copilot Fusion (router; `is_router: true`) | max | 71.21% ±2.88 | $1,987 (~$6.02) |
| 2 | Codex | GPT-6.3 Astra | max | 68.18% ±2.10 | $1,653 (~$5.01) |
| 3= | Claude Code | Claude Opus 5.5 | max | 65.76% ±3.11 | $4,719 (~$14.30) |
| 3= | Claude Code | Claude Fable 5.2 | max | 65.76% ±2.85 | $16,493 (~$49.98) |
| 5 | Antigravity CLI | Gemini 4 Carbon | high | 64.55% ±3.23 | $1,358 (~$4.12) |
| 6 | Claude Code | Claude Sonnet 5.5 | max | 63.94% ±3.00 | $7,334 (~$22.22) |
| 7 | Codex | GPT-6.2 Astra | max | 62.12% ±2.30 | $1,409 |
| 8 | Codex | GPT-6.2 Sol | max | 61.52% ±2.75 | $349 (~$1.06) |
| 9 | Antigravity CLI | Gemini 4 Neon | xhigh | 61.21% ±2.85 | $1,922 (~$5.82) |
| 10 | Codex | GPT-6.1 Sol | max | 60.91% ±2.97 | $634 |
| 13= | Claude Code | Kimi K3.1 Pro (open weights) | max | 59.70% ±4.18 | $1,087 |
| 17 | Antigravity CLI | Gemini 4 Hydrogen | high | 56.36% ±2.97 | $784 |
| 18 | Antigravity CLI | Gemini 4 Argon | high | 55.45% ±2.85 | $1,109 |
| 28 | Muse Code | Meta Muse Ember 1.1 | xhigh | 47.27% | $34 |
| 30= | mini-swe-agent | Qwen4 Max | xhigh | 45.15% | $1,287 |
| 33 | Claude Code | GLM 5.4 | max | 44.24% | $1,518 |
| 36 | Claude Code | Claude Haiku 5.5 | max | 40.00% | $952 |
| 37 | Grok Build | **Grok 4.7** | xhigh | **38.79% ±3.59** | $3,683 |
| 38= | Claude Code | DeepSeek V4.1 Flash 1017 (open weights) | max | 38.48% | $185 |

- **Effort sweeps on the same official board show what lower reasoning settings cost.** All runs below are from the [tbench.ai TB 4.1 leaderboard](https://www.tbench.ai/leaderboard/terminal-bench/4.1).
  - GPT-6 Astra (Codex): low 50.91%, medium 55.15%, high 60.00%, xhigh 59.70%, max 60.30%.
  - Claude Fable 5.1 (Claude Code): low 43.33%, medium 53.94%, high 54.85%, xhigh 57.58%, max 57.27%.
  - Claude Opus 5 (Claude Code): low 34.85%, medium 45.15%, high 49.70%, xhigh 53.33%, max 52.12%.
- **OpenAI's own figures for GPT-6.3 Astra on Terminal-Bench 4.1 (vendor-reported):**
  - GPT-6.3 Astra 67.3% at $4.40/task.
  - Opus 5.5 65.8% ($14.30), Fable 5.2 65.8% ($49.98) and Gemini 4 Neon 61.2% ($5.82).
  - The competitor costs match the official board's per-trial costs exactly. OpenAI's own 67.3%/$4.40 differs from the board's 68.18%/$5.01 "max" entry, so OpenAI probably used a different effort setting.
  — [OpenAI, Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- Google's own Terminal-Bench 4.1 figure for Gemini 4 Neon is reportedly 65.2%, versus 61.2% in OpenAI's table. — [MarkTechPost (secondary)](https://www.marktechpost.com/2026/12/12/openai-gpt-6-3-astra-release/)
  - Artificial Analysis independently measured Gemini 4 Neon (xhigh) at 65.2% on TB 4.1, which is consistent with Google's number. — [Artificial Analysis models leaderboard (embedded data)](https://artificialanalysis.ai/leaderboards/models)

**Independent re-runs of Terminal-Bench 4.1 with different harnesses**
- Artificial Analysis TB 4.1 runs (effort in parentheses; harness not stated):
  - GPT-6.3 Astra: 66.7% (xhigh), 66.2% (max), 64.1% (high), 60.6% (medium).
  - Gemini 4 Carbon: 66.2% (high), 61.6% (medium).
  - Gemini 4 Neon: 65.2% (xhigh), 63.6% (high), 55.1% (medium).
  - Claude Sonnet 5.5: 65.2% (max).
  - Claude Fable 5.2: 61.6% (max), 61.6% (xhigh), 60.1% (high), 54.5% (medium).
  - GPT-6.2 Sol: 60.1% (max).
  - Claude Opus 5.5: 59.1% (max), 56.1% (high), 53.0% (medium).
  — [Artificial Analysis models leaderboard (embedded data)](https://artificialanalysis.ai/leaderboards/models)
- Vals Index v2.3 TB 4.1 component, updated Dec 12, 2026: GPT-6.3 Astra 71.7%, Claude Fable 5.2 66.2%, GPT-6.2 Astra 65.7%, Gemini 4 Carbon 64.1%, Kimi K3.1 Pro 64.1%, Gemini 4 Neon 63.6%, Claude Sonnet 5.5 63.6%, Claude Opus 5.5 62.1%, GPT-6.2 Sol 58.1% and Gemini 4 Hydrogen 53.5%. — [Vals Index](https://www.vals.ai/benchmarks/vals_index)

**Terminal-Bench 4.0 (Vals run; archived and superseded by 4.1; updated Dec 9, 2026)**
- Setup: every model ran in the same Mini-SWE-agent harness with bash as the only tool and no step or cost limit. Each task had an 8-hour time limit, and scores are avg@3.
- Scores:
  - Frontier: GPT-6.3 Astra 68.69%, Claude Fable 5.2 65.15%, Claude Opus 5.5 65.15%, Claude Sonnet 5.5 64.14%, Kimi K3.1 Pro 63.64%.
  - Next tier: GPT-6.2 Astra 63.13%, Gemini 4 Carbon 63.13%, Gemini 4 Neon 61.62%, GPT-6.2 Sol 60.61%.
  - Trailing: Grok 4.7 28.79%, Claude Haiku 5.5 36.36%, DeepSeek V4.1 Flash 1017 31.82%.
- Task mix: 66 tasks covering Software 18, Science 14, ML 11, **Operations 9**, Hardware 5, Security 5 and Media 4. The median expert time estimate is 4 hours, with a range from under 1 hour to 60 hours.
- Vals says 4.0 scores are not comparable to 2.1, which used the Terminus 2 harness and 89 tasks and was mostly software engineering.
— [Vals Terminal-Bench 4.0](https://www.vals.ai/benchmarks/terminal-bench-4)

**Terminal-Bench 2.0 (archived; older-generation models; label as mid-2026 data)**
- Vals TB 2.0 board, last updated Jun 4, 2026. Every model used the Terminus 2 harness on 89 tasks, scored pass@1.
- Scores: GPT-5.5 73.20%, Claude Opus 4.8 70.04%, Claude Opus 4.7 68.54%, Gemini 3.5 Flash 67.42%, Gemini 3.1 Pro Preview 67.42%, GPT-5.3 Codex 64.05%, Grok 4.3 43.45%.
- The page says TB 2.0 "has been superseded by Terminal-Bench 4.0."
— [Vals Terminal-Bench 2.0](https://www.vals.ai/benchmarks/terminal-bench-2)
- The TB 2.0 agent board (mirror) has 142 submissions with a median of 44%.
  - Top entries: NexAU-AHE + GPT-5.5 84.7% ±2.1, LemonHarness (multi-model) 84.5%, Capy + GPT-5.5 83.1%, Codex CLI + GPT-5.5 82.2%, WOZCODE + Claude Opus 4.7 80.2%, TongAgents + Gemini 3.1 Pro 80.2%.
  - The page lists versions 2.1, 3.0, 4.0 and 4.1.
  - The page says "only 3" entries cross 80%, but its own table shows 7. This is an internal inconsistency.
  — [Snorkel TB 2.0 leaderboard mirror](https://snorkel.ai/leaderboard/terminal-bench-2-0/)
- Terminal-Bench 2.1 repaired 11 broken TB 2.0 tasks. The same paper reports that harness-driven score gaps are "substantially larger than the standard errors" of most leaderboard entries. — [Benchmarks as Software (arXiv 2611.08417), via search snippet](https://arxiv.org/pdf/2611.08417)

### Inferences
- **Harness and effort choices move scores by about as much as the gaps between top models.**
  - Kimi K3.1 Pro scores 63.6% in Mini-SWE-agent (Vals TB 4.0) but 59.7% in Claude Code (official TB 4.1).
  - Grok 4.7 scores 38.8% in its own Grok Build harness but 28.8% in Mini-SWE-agent.
  - Fable 5.2 scores 65.8% officially but 61.6% in AA's run.
  - Treat GPT-6.3 Astra, Fable 5.2, Opus 5.5, Gemini 4 Carbon and Sonnet 5.5 as a statistical tier, roughly 61–68%. GPT-6.3 Astra is the most consistent #1 among single models across the official board, Vals TB 4.0, Vals Index TB 4.1 and AA, except that AA has Carbon tied with it.
- **Cost per task differs by about 10×.** Fable 5.2 costs about $50 per official trial versus about $5 for GPT-6.3 Astra and about $4 for Gemini 4 Carbon. On consumer plans that bill by usage, Fable will burn through limits far faster (see Q7).
- **Only about 9 of 66 TB 4.x tasks are "Operations".** The benchmark leans toward software, science and ML work, so it is an imperfect proxy for CyberPatriot-style Linux/Windows hardening.
- **Grok 4.7 trails the leaders by roughly 25–30 points** on every Terminal-Bench run found.
- **Effort matters more at the low end than the high end.** Moving from max to high costs only 0–3 points, and from max to medium about 5–8 points. Moving to low costs 9–17 points. That is relevant if a $20 tier caps effort.

### Gaps
- The Terminal-Bench 4.1 task list and category breakdown could not be fetched directly. The 66-task count comes from the 330 trials and matches Vals' TB 4.0 description, but whether 4.1 kept the same "Operations 9 / Security 5" mix is unconfirmed.
- GitHub Copilot "Copilot Fusion" pricing and plan availability were not researched. It is a router across models and ran at "max" effort.
- No Terminal-Bench 1.x data was gathered; it is long superseded.

---

## Q2. Computer-use benchmarks (OSWorld / OSWorld-Verified / OSWorld 2.0, Windows Agent Arena): which models lead?

### Takeaway
OSWorld 1.0/Verified is saturated. Self-reported top scores of 85–86% exceed the 72.36% human baseline.

The current benchmark is **OSWorld 2.0**: 108 long-horizon professional workflows, with v2.1 the latest task release. Its official board (updated Dec 1, 2026) has **not yet added Fable 5.2, GPT-6.x or Gemini 4**. Its best official end-to-end model run is Claude Opus 5 (max effort, batched tools) at 44.3% binary / 77.7% partial on the full set.

Vendor-reported OSWorld 2.1 offline-set partial scores put **Claude Fable 5.2 at 89.3%**, ahead of Opus 5.5 (87.2%), Gemini 4 Carbon (81.5%) and GPT-6 Astra (79.5%). These figures come from Anthropic.

No current Windows Agent Arena results were found for Dec-2026 frontier models.

### Cited Findings
- The OSWorld 1.0 site now says "2026-06-26: OSWorld 2.0 is now available!" The original paper's human baseline is 72.36%. — [OSWorld v1 site](https://osworld-v1.xlang.ai/)
- **OSWorld-Verified / 1.0 aggregator (mostly self-reported):**
  - Scores: Qwen3.8-Max 86.1% (Aug 3, 2026), Claude Mythos Preview 85.4%, Claude Mythos 5 85.0%, Claude Fable 5 85.0%, Claude Opus 4.8 83.4%, MiMo-V2.6-Pro 82.0%, Claude Sonnet 5 81.2%, GPT-5.4 75.0% (Mar 2026).
  - The page warns that rows differ in evaluator, harness, step budget and verification level, and that Anthropic's revised harness makes its newer scores not comparable to older ones.
  - No entries exist for Fable 5.2, GPT-6.2/6.3 or Gemini 4.
  — [Steel.dev OSWorld leaderboard](https://leaderboard.steel.dev/leaderboards/osworld/)
- **What OSWorld 2.0 measures:** 108 long-horizon workflows across 7 professional domains, with a median human time of about 1.6 hours.
  - Example tasks: tracing order evidence across Gmail and a bank site; reacting to a new email that changes the task.
  - At launch (June 2026), the best model was Claude Opus 4.8 (max thinking, batched tools) at 20.6% binary / 54.8% partial. GPT-5.5 plateaued near 14%.
  — [OSWorld 2.0 site](https://osworld-v2.xlang.ai/)
- **OSWorld 2.0 official results file** (updatedAt 2026-12-01, 500-step budget; "official" flag as given in the file):
  - Claude Opus 5, max effort, batched tools, v2.1: **full set 44.33% binary / 77.67% partial; offline subset 48.65% / 79.2%**.
  - Claude Opus 5 at lower efforts on the v2.1 full set: high 36.89%/68.92%, xhigh 33.33%/73.11%, medium 33.01%/64.85%, low 18.81%/59.09%.
  - MuseSpark 1.3 (max), v2.1 full: 39.25%/69.56%.
  - GPT-5.6 Sol (max), v2026.08.08 full: 27.34%/62.72%.
  - Agentic frameworks: NVIDIA NOCA with Claude Opus 5.5 scored 44.44% binary / 83.0% partial (v2.1, not flagged official), and "Darwinx" with Opus 4.8 scored 44.44%/75.97%.
  - No Fable 5.x, GPT-6.x or Gemini 4 rows exist.
  — [OSWorld 2.0 official-results.json](https://osworld-v2.xlang.ai/static/data/leaderboard/official-results.json)
- **Anthropic's Fable page (vendor-reported), "OSWorld 2.1 (offline set, partial)":** Claude Fable 5.2 89.3%, Claude Fable 5.1 83.5%, Claude Opus 5.5 87.2%, GPT-6 Astra 79.5%, Gemini 4 Carbon 81.5%. Note the comparison uses GPT-6 Astra, not GPT-6.2/6.3 Astra. — [Anthropic, Claude Fable](https://www.anthropic.com/claude/fable)
- **OSWorld 2.0 aggregator of self-reported entries:**
  - Partial scores: Claude Fable 5.1 77.9% ("run modified tasks and grading; not comparable"), GPT-6 Astra 72.6% (offline subset), Claude Opus 5 70.6%, GPT-6.1 Sol 70.5% (offline subset), Gemini 4 Argon 69.2% (best of 3 runs, offline subset).
  - The page warns that OSWorld 2.0 partial scores are not comparable to OSWorld 1.0/Verified pass rates.
  — [Steel.dev OSWorld 2.0 leaderboard](https://leaderboard.steel.dev/leaderboards/osworld-2/)
- **Contradiction:** Presenc.ai (secondary) cites 81.8% partial for Opus 5.5 on v2.1, but the official JSON shows NOCA+Opus 5.5 at 83.0% partial, and Anthropic's own page says 87.2% on the offline set. These differ by subset, harness and source. — [Presenc.ai OSWorld 2026 summary (search snippet)](https://presenc.ai/research/osworld-computer-use-leaderboard-2026); [OSWorld 2.0 official-results.json](https://osworld-v2.xlang.ai/static/data/leaderboard/official-results.json)
- **Windows Agent Arena:** the original best agent (Navi) solved 19.5% of tasks versus 74.5% for humans (2024). — [Microsoft Windows Agent Arena project page](https://www.microsoft.com/applied-sciences/projects/windows-agent-arena)
  - A 2026 academic paper reports GPT-5 + GUI-HARVEST at 64.75 on WAA (50 steps) versus 50.88 for GPT-5 + Agent S3. This is a self-reported search snippet and was not verified. — [GUI-HARVEST, arXiv 2610.00948](https://arxiv.org/pdf/2610.00948)

### Inferences
- **For GUI computer use, Anthropic models dominate every board that has data.** That includes the official OSWorld 2.0 runs and Anthropic's vendor table, and Anthropic has the most entries on both. Independent OSWorld 2.0 verification of Fable 5.2, GPT-6.3 Astra and Gemini 4 Neon/Carbon does not exist yet, so the "Fable 5.2 leads computer use" claim currently rests on Anthropic's own numbers.
- **OSWorld 2.0 binary completion is still under 50%** even for the best runs. Agents fail long multi-step workflows that depend on hidden state and verification. CyberPatriot images reward finding hidden misconfigurations, which is exactly this failure mode.
- **OSWorld 2.0 tasks are office/professional workflows**, not OS hardening. It measures GUI dexterity and long-horizon state tracking, not knowledge of Windows Group Policy or Linux PAM.

### Gaps
- No Dec-2026 Windows Agent Arena (or other Windows-specific GUI benchmark) results exist for GPT-6.x, Fable 5.x or Gemini 4.
- The OS mix of OSWorld 2.0 (Ubuntu vs Windows VM) was not confirmed from the sources fetched.
- AndroidWorld results were not researched (low relevance to CyberPatriot).

---

## Q3. Benchmarks specifically on Linux/Windows administration, PowerShell, shell scripting or DevOps

### Takeaway
No widely tracked, current leaderboard specifically measures Windows/PowerShell administration or Linux hardening for Dec-2026 frontier models. The closest proxies are:
- Terminal-Bench 4.x, including its "Operations" category.
- TerminalWorld, a NeurIPS 2026 benchmark mined from real terminal recordings. Its best pass rate is 62.5%, and it correlates only weakly with Terminal-Bench (r = 0.20).
- Artificial Analysis' sparsely populated ITBench-AA and EnterpriseOps-Gym-AA evals.

### Cited Findings
- **TerminalWorld (arXiv 2605.22535; v1 May 21, 2026, v2 Nov 4, 2026; NeurIPS 2026 Evaluations & Datasets track):**
  - Built from 80,870 real terminal recordings, yielding 1,530 validated tasks in 18 real-world categories with 1,280 unique commands. A Verified subset has 200 tasks.
  - Eight frontier models and six agents were tested. The best pass rate was "only 62.5%." Per-model scores were not visible on the abstract page.
  - TerminalWorld shows only weak correlation with Terminal-Bench (Pearson r = 0.20).
  — [TerminalWorld, arXiv 2605.22535](https://arxiv.org/abs/2605.22535)
- **Terminal-Bench 4.0 task mix:** "Operations" is 9 of 66 tasks and "Security" is 5 of 66. — [Vals Terminal-Bench 4.0](https://www.vals.ai/benchmarks/terminal-bench-4)
- **Artificial Analysis tracks two IT/operations evals, but coverage of top models is sparse.**
  - ITBench-AA (an IT automation eval) has a score only for Claude Opus 5.5 (Max), at 38.2%, among the top ~30 models.
  - EnterpriseOps-Gym-AA has scores only for GPT-6.2 Sol: Max 28.9%, Xhigh 26.3%, High 23.4%, Medium 21.4%.
  - AutomationBench-AA (business workflow automation) is broad: Gemini 4 Neon xhigh 79.3%, Gemini 4 Carbon high 77.8%, Claude Fable 5.2 max 76.4%, GPT-6.3 Astra max 76.2%, Claude Sonnet 5.5 max 71.8%, Claude Opus 5.5 max 69.5%.
  — [Artificial Analysis models leaderboard (embedded data)](https://artificialanalysis.ai/leaderboards/models)
- **Anthropic's AutomationBench (vendor-reported):** Gemini 4 Carbon 53.9%, Claude Fable 5.2 51.4%, Opus 5.5 42.5%, GPT-6 Astra 41.4%. Anthropic concedes Gemini leads here. — [Anthropic, Claude Fable](https://www.anthropic.com/claude/fable)
- **A broad arXiv search turned up adjacent but not sysadmin-specific benchmarks:**
  - FDE-Bench: agents configuring deployment environments.
  - DeployBench: deploying research artifacts.
  - Agent-Diff: enterprise API tasks, which describes Terminal-Bench as targeting system-administration tasks.
  - None of these had Dec-2026 frontier-model results in the snippets.
  — [FDE-Bench, arXiv 2609.27571](https://arxiv.org/pdf/2609.27571); [DeployBench, arXiv 2606.05238](https://arxiv.org/pdf/2606.05238); [Agent-Diff, arXiv 2602.11224](https://arxiv.org/html/2602.11224v1)

### Inferences
- **The best available proxy for CyberPatriot's Linux side is Terminal-Bench 4.1 plus TerminalWorld.** The r = 0.20 correlation means a high Terminal-Bench rank does not guarantee strength on everyday real-world terminal operations, which look more like CyberPatriot.
- **For the Windows side**, no benchmark checks PowerShell, Group Policy, `secpol`, `net user` or Windows service configuration at scale. Model choice for Windows hardening has to be inferred from general reasoning, low hallucination (Q5) and OSWorld-style GUI ability (Q2).

### Gaps
- No PowerShell-specific benchmark, Windows Server administration benchmark, current NL2Bash leaderboard or "ShellBench" result was found.
- TerminalWorld per-model scores (which models scored 62.5%) were not retrievable from the abstract page.
- ITBench-AA and EnterpriseOps-Gym-AA lack scores for most frontier models.

---

## Q4. General aggregate leaderboards: who is on top as of Dec 2026?

### Takeaway
The top tier is a three-way race between **Claude Fable 5.2, GPT-6.3 Astra / GPT-6.2 Astra, and Gemini 4 Neon/Carbon**. The leader depends on the index:

| Index | Leader | Runner(s)-up |
|---|---|---|
| Artificial Analysis | Fable 5.2 Max, 64.8 | GPT-6.3 Astra Max, 64.0 |
| Epoch ECI | Fable 5.2, 172.4 | GPT-6.2 Astra 170.8 and Gemini 4 Neon 170.8 (CIs overlap; GPT-6.3 not yet rated) |
| Vals Index v2.3 | GPT-6.3 Astra, 71.7% | Fable 5.2, 70.4% |
| LMArena text | Gemini 4 Carbon, ~1539 | Google holds ranks 1–3; no OpenAI model in the top 15 |

xAI's Grok 4.7 and the open-weight models trail by a wide margin.

### Cited Findings
- **Artificial Analysis Intelligence Index (v5.0.2 per OpenAI's table; values from AA's embedded data):**
  - By model and effort setting: Claude Fable 5.2 (Max) 64.8 / (Xhigh) 62.2 / (High) 61.9 / (Medium) 56.3 / (Low) 53.9.
  - GPT-6.3 Astra (Max) 64.0 / (Persistent) 63.0 / (Xhigh) 62.2 / (High) 61.1 / (Medium) 57.2.
  - Gemini 4 Neon (Xhigh) 61.5 / (High) 59.8 / (Medium) 54.9. Gemini 4 Carbon (High) 60.1 / (Medium) 58.4 / (Low) 54.2.
  - Claude Opus 5.5 (Max) 59.1 / (High) 51.8 / (Medium) 48.3. GPT-6.2 Sol (Max) 57.3.
  - Claude Sonnet 5.5 (Max) 54.7. Gemini 4 Hydrogen (Xhigh) 54.1. GPT-6.1 Terra (Max) 51.4. Gemini 4 Argon (High) 50.5.
  - Kimi K3.1 Pro (best open weights) 46.6. **Grok 4.7 (Xhigh) 35.4** (AA lists the creator as "SpaceXAI").
  — [Artificial Analysis models leaderboard](https://artificialanalysis.ai/leaderboards/models); [AA Omniscience page data](https://artificialanalysis.ai/evaluations/omniscience); index version per [OpenAI GPT-6.3 Astra post](https://openai.com/index/introducing-gpt-6-3-astra/)
  - GPT-6.2 Astra does not appear in the AA data fetched.
  - The Claude rows carry a "Default Fallback" label whose meaning was not determined.
- **Epoch Capabilities Index (updated Dec 15, 2026; 95% CI in brackets):**
  - Claude Fable 5.2 172.35 [169.23–175.91]; GPT-6.2 Astra 170.77 [167.75–174.29]; Gemini 4 Neon 170.75 [167.70–174.28].
  - GPT-6 Astra 168.50; Gemini 4 Carbon 168.45; GPT-6.1 Sol 167.96; Claude Opus 5.5 167.89; GPT-6.2 Sol 167.58; Claude Sonnet 5.5 165.86.
  - Kimi K3.1 Pro 160.93 (top open-weights); Qwen4-Max 159.81; DeepSeek V4.1 Flash 1017 158.85; **Grok 4.7 156.46**.
  - GPT-6.3 Astra is not yet listed.
  - Scale anchors: Claude 3.5 Sonnet = 130 and GPT-5 = 150. Each model needs at least 4 benchmarks.
  — [Epoch ECI page](https://epoch.ai/benchmarks/eci); [Epoch ECI CSV](https://epoch.ai/data/eci_scores.csv)
- **Vals Index v2.3 (released Dec 9, updated Dec 12, 2026):**
  - GPT-6.3 Astra 71.74%, Claude Fable 5.2 70.35%, Gemini 4 Neon 69.76%, Claude Sonnet 5.5 69.67%, Gemini 4 Carbon 69.27%, Claude Opus 5.5 68.60%, Gemini 4 Hydrogen 67.30%, GPT-6.2 Astra 66.91%, GPT-6.2 Sol 65.00%, Kimi K3.1 Pro 61.15%.
  - Components are weighted by US GDP share: Finance 8.0, Coding 5.6 (Terminal-Bench 4.1, Vibe Code, Code Migration), Legal 1.2, Tax 0.5.
  — [Vals Index](https://www.vals.ai/benchmarks/vals_index)
- **LMArena / Arena text** (mirror; "results updated 2026-12-04"):
  - Gemini 4 Carbon 1538.9, Gemini 4 Argon 1527.7, Gemini 4 Neon 1522.9, Claude Opus 5.5 1514.1, Claude Fable 5.1 1511.8, Claude Opus 5 1506.2, Meta Muse Wonder 1503.7, Gemini 4 Hydrogen 1502.1.
  - No OpenAI or Fable 5.2 entry appears in the top 15.
  — [Pydantic model registry LMArena mirror](https://pydantic.dev/models/benchmarks/lmarena/)
  - A Dec 12, 2026 article reports Gemini 4 Carbon (High) leading by 7 points, Google at ranks 1–3, Anthropic with 8 of the top 15 and OpenAI with none, across 427 models and 9.24M votes. This is a search snippet; the page returned 403. — [FourWeekMBA](https://fourweekmba.com/ai-arenas-top-15-has-no-openai-model-anthropic-holds-8-spots/)
  - **Contradiction:** BenchLeader lists Carbon at 1527 (Nov 22 data). — [BenchLeader (search snippet)](https://www.benchleader.com/benchmarks/lmarena_text)
  - The official arena.ai page returned 403, and the WebDev arena was not obtained.
- **BenchLM composite (third-party aggregator; lower confidence):** GPT-6.3 Astra 94.2, Claude Fable 5.2 93.3, Gemini 4 Neon 92.4, GPT-6.2 Astra 91.4, Gemini 4 Carbon 88.6, GPT-6.2 Sol 85.6, Claude Opus 5.5 82.3. Updated Dec 14, 2026. — [BenchLM frontier models](https://benchlm.ai/frontier-ai-models)
- **Humanity's Last Exam (AA run):** Claude Fable 5.2 Max 74.3%, Opus 5.5 Max 61.4%, Sonnet 5.5 Max 55.0%. GPT-6.3 Astra and Gemini 4 Neon have no HLE value in AA's data. — [Artificial Analysis models leaderboard](https://artificialanalysis.ai/leaderboards/models)

### Inferences
- **Overall reasoning is essentially tied** among Fable 5.2, GPT-6.3/6.2 Astra and Gemini 4 Neon. The Epoch CIs overlap almost completely, and the AA gap is under 1 point.
- **Arena (human preference) favors Gemini 4.** Agentic/professional indices (Vals, TB) slightly favor GPT-6.3 Astra. Knowledge/reasoning indices (AA, Epoch, HLE) slightly favor Fable 5.2.
- **Sonnet 5.5 is unusually strong for its price.** It scores 69.67% on the Vals Index (#4) and 63.9–65.2% on TB 4.1, at $2/$10 per M tokens in the API. That matters for $20-tier users (Q7).
- **Grok 4.7 is roughly a generation behind** on every aggregate (AA 35.4; ECI 156.5, below Claude Haiku 5.5's 160.1).

### Gaps
- LiveBench: livebench.ai now brands itself "LiveBench 2.0," but the leaderboard content did not render, so no scores were obtained.
- Scale SEAL leaderboards appear stale (see Q6).
- The official LMArena/arena.ai page and WebDev arena standings could not be fetched (403).
- No AA Intelligence Index value was found for GPT-6.2 Astra.

---

## Q5. Hallucination / factual accuracy for the top models

### Takeaway
Under Artificial Analysis' AA-Omniscience v1.1 (Oct 2026), the measurements diverge sharply:
- **Claude Fable 5.2 knows the most.** It has the highest accuracy (79.1%) and the highest Omniscience net score (66.8).
- **Fable 5.2 and GPT-6.3 Astra also guess a lot when wrong.** Their hallucination rates are 59.3% and 64.0%.
- **Gemini 4 models abstain far more**, with hallucination rates of 8.5–14.4%. Gemini 4 Carbon (High) is at 11.4% and Neon (Xhigh) at 14.4%.

The Vectara summarization-faithfulness leaderboard has not yet tested the newest models. Its latest entries show GPT-6 Sol 6.5%, GPT-6 Astra 8.7%, Claude Opus 5.5 9.9% and Gemini 4 Argon 12.1%.

### Cited Findings
- **AA-Omniscience method:** v1.1 has 3,000 questions across 6 domains and was launched Oct 2026, with all runs done independently by AA.
  - Net score ranges from −100 to 100. It "rewards correct answers, penalizes hallucinations, and has no penalty for refusing to answer."
  - Hallucination rate is incorrect / (incorrect + partial + not attempted), i.e. how often the model guesses wrong instead of abstaining.
  — [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience)
- **AA-Omniscience per-model values (from AA embedded data):**

| Model (effort) | Omniscience net score | Accuracy | Hallucination rate | Attempt rate |
|---|---|---|---|---|
| Claude Fable 5.2 (Max) | 66.8 | 79.1% | 59.3% | 94.8% |
| Gemini 4 Neon (Xhigh) | 54.8 | 60.5% | **14.4%** | 67.5% |
| Gemini 4 Carbon (High) | 53.5 | 58.3% | **11.4%** | 64.3% |
| Claude Opus 5.5 (Max) | 48.1 | 65.5% | 50.3% | 86.7% |
| Gemini 4 Hydrogen (Xhigh) | 46.3 | 50.5% | **8.5%** | 56.0% |
| GPT-6.3 Astra (Max) | 43.2 | 65.4% | 64.0% | 89.6% |
| GPT-6.2 Sol (Max) | 40.4 | 61.6% | 55.4% | 85.4% |
| Grok 4.7 (Xhigh) | 31.2 | 42.7% | 20.0% | 55.7% |
| Claude Sonnet 5.5 (Max) | 30.5 | 51.5% | 43.3% | 76.3% |
| Kimi K3.1 Pro | 29.9 | 48.9% | 37.3% | 69.8% |
| GPT-6.1 Terra (Max) | 29.6 | 47.6% | 34.5% | 68.4% |
| DeepSeek V4.1 Flash 1017 (Max) | 0.9 | 39.6% | 64.1% | 82.5% |
| GPT-6 Luna (Max) | −8.3 | 39.6% | 79.3% | 90.4% |

  Source for the table above: [AA-Omniscience (embedded data)](https://artificialanalysis.ai/evaluations/omniscience).

- **Effort affects hallucination too.** AA "non-hallucination" (1 − hallucination rate) values:
  - GPT-6.3 Astra: 36.0% at Max, 41.8% at Xhigh, 47.0% at High, 50.0% at Medium. Lower effort hallucinates less here.
  - Gemini 4 Carbon: 95.8% at Medium vs 88.6% at High.
  - Claude Fable 5.2: 40.7% at Max, 42.0% at High, 41.5% at Medium.
  — [Artificial Analysis models leaderboard (embedded data)](https://artificialanalysis.ai/leaderboards/models)
- **AA's page names its lowest-hallucination models** as Gemini 4 Carbon (Medium) 4%, Gemini 4 Argon (High) 4% and LFM3-1.7B 8%. These differ from the 11.4% Carbon-High value above because of different effort variants. — [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience)
- **Vectara Hallucination Leaderboard** (grounded summarization; last updated Nov 30, 2026):
  - openai/gpt-6-sol 6.5%, openai/gpt-6-astra 8.7%, openai/gpt-5.5 9.3%, anthropic/claude-opus-5-5 9.9%, google/gemini-3.1-pro-preview 10.4%, anthropic/claude-sonnet-4-6 10.6%, google/gemini-4-argon 12.1%, openai/gpt-5.6-sol 12.4%.
  - Best overall is antgroup/finix_s1_32b at 1.8%.
  - It does **not** include Fable 5.2, GPT-6.2/6.3 or Gemini 4 Neon/Carbon/Hydrogen.
  — [Vectara hallucination leaderboard README](https://github.com/vectara/hallucination-leaderboard)

### Inferences
- **For CyberPatriot, the most relevant failure is a confidently wrong command or setting.** Examples: a nonexistent registry key, a wrong `sshd_config` directive, or a PowerShell cmdlet that does not exist. AA's hallucination rate measures this "guess instead of abstain" behavior most directly.
- **Gemini 4 Neon/Carbon are about 4–5× less likely than Fable 5.2 or GPT-6.3 Astra to bluff when they do not know.** Fable 5.2 knows the most in absolute terms.
- **A practical reading:** Fable/GPT for raw capability, but verify every command. Gemini for fewer confident fabrications, at the cost of more "I don't know" answers.
- **Lower reasoning effort does not necessarily raise hallucination.** For GPT-6.3 Astra it lowers it.

### Gaps
- No current SimpleQA (or SimpleQA-Verified) scores for Dec-2026 models were found.
- No hallucination measurement specific to CLI/sysadmin commands was found (e.g., rate of invented flags or cmdlets).

---

## Q6. Coding benchmarks (brief supporting context)

### Takeaway
SWE-bench Verified/Pro are no longer what vendors headline for Dec-2026 models; they now cite FrontierCode 2.0, FrontierSWE v2 and Vals Code Migration. On those, Fable 5.2 and GPT-6.3 Astra are roughly tied at the top. Scale's public SWE-Bench Pro page appears stale.

### Cited Findings
- **Anthropic (vendor-reported):**
  - FrontierCode 2.0: Fable 5.2 49.1% (Xhigh), Opus 5.5 45.5%, GPT-6 Astra 42.8%, Gemini 4 Carbon 41.1%.
  - FrontierSWE v2: Fable 5.2 69.9%, GPT-6 Astra 65.5%, Opus 5.5 62.3%, Gemini 4 Carbon 61.2%.
  — [Anthropic, Claude Fable](https://www.anthropic.com/claude/fable)
- **OpenAI (vendor-reported):**
  - FrontierCode-AA 2.0: Fable 5.2 48.8%, GPT-6.3 Astra 48.4%, Opus 5.5 46.9%, Gemini 4 Neon 44.4%.
  - Vals Code Migration v1.1: GPT-6.3 Astra 89.6%, Fable 5.2 85.8%, Opus 5.5 80.5%, Gemini 4 Neon 75.8%.
  — [OpenAI, Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- **Scale SWE-Bench Pro (public) page:** the top entries are Muse Spark 1.1 61.50%, gpt-5.4 (xHigh) 59.10% and claude-opus-4-6 51.90%. No GPT-6.x, Fable 5.x or Gemini 4 entries appear and no update date is shown, so it is likely stale. — [Scale Labs SWE-Bench Pro](https://labs.scale.com/leaderboard/swe_bench_pro_public)

### Inferences
- Coding leadership mirrors Terminal-Bench: GPT-6.3 Astra and Fable 5.2 are effectively tied, with Gemini slightly behind.

### Gaps
- No current independent SWE-bench Verified or SWE-bench Pro numbers were found for Dec-2026 frontier models.

---

## Q7. Which top scores use settings a ~$20/month subscriber can actually access?

### Takeaway
Most headline agentic scores use "max" (or "xhigh") effort in a vendor CLI harness, and several use models that the $20 tiers do not include in their base quota.

| Plan (≈$20) | Best model at that tier | Main restriction | Benchmark impact |
|---|---|---|---|
| Claude Pro ($20/mo) | Opus 5.5 / Sonnet 5.5 (Claude Code included) | Fable 5.2 only via paid usage credits; included in Max ($100) up to half the weekly limit | Fable's ~$50/task TB cost makes it impractical on Pro |
| Google AI Pro ($19.99) | Gemini 4 Neon (app + Antigravity) | Gemini 4 Carbon, the #1 LMArena model and lowest-hallucination top model, is Ultra-only ($99.99+) | Neon's own numbers apply |
| ChatGPT Plus ($20) | GPT-6.3 Astra (ChatGPT + Codex) | Per-plan effort ceilings (max vs high) are undocumented | Headline TB score uses max effort |

### Cited Findings
- **Anthropic pricing page:**
  - Pro is "$17 per month with annual subscription discount ($200 billed up front). $20 if billed monthly." It includes Claude Code, "More Claude models" and "**Fable, paid with usage credits**."
  - Max is $100/month with "5x Pro usage" and "**Fable included, up to half your weekly limit**."
  - Ultra is $200/month with "10x Pro usage" and no 5-hour limit.
  - API prices: Fable 5.2 $8/$40 per M input/output; Opus 5.5 $4/$20 (AA lists the same).
  — [Anthropic pricing](https://www.anthropic.com/pricing); [AA models data](https://artificialanalysis.ai/leaderboards/models)
- **Google AI plans:**
  - Google AI Plus $4.99: Gemini 4 Hydrogen.
  - Google AI Pro $19.99: **Gemini 4 Neon** in the Gemini app and Antigravity.
  - Google AI Ultra $99.99 (5x) / $199.99 (20x): "higher access to **Gemini 4 Carbon** and Gemini 4 Neon."
  - Deep Think is not mentioned on the plans page.
  — [Google Gemini plans](https://gemini.google/plans/)
- **OpenAI GPT-6.3 Astra:**
  - "rolling out to Plus, Pro, Business, Edu, and Enterprise users" in ChatGPT and Codex. Plus/Pro/Business usage is "3x GPT-6.2 Astra."
  - Persistent mode (up to 24 h per problem) is in Codex and the Responses API; the plan restriction is not stated.
  — [OpenAI, Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
  - GPT-6.2 Astra and Sol reached "Plus, Pro, Enterprise, and Edu users" in "ChatGPT Work and Codex" on Nov 17, 2026. Ultrafast mode is limited to the Pro 200/Pro 500 tiers. — [OpenAI on X](https://x.com/OpenAI/status/2122750135608528984)
- **OpenAI help center:**
  - Effort is described only as "Lower/Medium/Higher effort." On Pro, the top level is "Pro" in chat and "Ultra" in Codex/Work.
  - Plus needs usage left in both the 5-hour and weekly windows. Per-plan effort ceilings are not listed.
  — [OpenAI Help: Managing usage with GPT-6 Astra in Work and Codex](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex)
- OpenAI's developer docs say GPT-6.3 Astra "doesn't support Pro mode or Ultrafast mode" (search snippet). — [OpenAI developer docs, GPT-6.3 Astra](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra)
- **Effort settings behind the headline scores:**
  - Official TB 4.1: Claude and OpenAI entries ran at "max"; Gemini Carbon at "high" and Neon at "xhigh".
  - AA's top Intelligence Index entries are "Max" variants.
  - OSWorld 2.0's best official run is Opus 5 at "max".
  — [tbench.ai TB 4.1](https://www.tbench.ai/leaderboard/terminal-bench/4.1); [AA models](https://artificialanalysis.ai/leaderboards/models); [OSWorld 2.0 results](https://osworld-v2.xlang.ai/static/data/leaderboard/official-results.json)

### Inferences
**Flags for the report writer:**
1. **Claude Fable 5.2 is not part of the $20 Claude Pro base quota** (pay-per-use credits only). Its #1 scores on AA, Epoch and Omniscience accuracy, and its 65.8% TB 4.1, are effectively Max-tier ($100+) or pay-as-you-go results for a student. The comparable Pro-tier Claude options are:
   - Opus 5.5: TB 4.1 65.76%, AA 59.1, ECI 167.9.
   - Sonnet 5.5: TB 4.1 63.94%, Vals Index 69.67%.
   - Both are presumed included in Pro under "More Claude models," but the pricing page text fetched does not name them explicitly.
2. **Gemini 4 Carbon is Ultra-only ($99.99+).** That covers its #1 LMArena rank, its 64.55% TB 4.1 and its 11.4% hallucination rate. The $19.99 AI Pro tier gets Gemini 4 Neon: TB 4.1 61.21% (xhigh), AA 61.5, ECI 170.8, 14.4% hallucination rate. Neon is still a top-3 model on Epoch and Vals.
3. **GPT-6.3 Astra is on ChatGPT Plus**, which makes it plausibly the strongest agentic-terminal model a $20 subscriber can use, with Codex included. Whether Plus can select "max" effort (used for the 68.18% official TB 4.1 score) is undocumented. The official effort sweep for GPT-6 Astra suggests "high" costs only about 0–1 point vs max, while "medium" costs about 5 points.
4. **Copilot Fusion (#1 at 71.2%) is a GitHub Copilot router at "max" effort.** Its consumer price and plan were not checked.

### Gaps
- Exact per-plan reasoning-effort ceilings (whether Plus, Claude Pro or AI Pro users can choose max/xhigh in Codex, Claude Code or Antigravity) were not found in official documentation.
- Whether Claude Pro's base quota explicitly includes Opus 5.5 and Sonnet 5.5 was not confirmed verbatim. The pricing page says only "More Claude models."
- Grok 4.7's consumer tier (SuperGrok/X Premium) was not researched, given its weak benchmark position.
