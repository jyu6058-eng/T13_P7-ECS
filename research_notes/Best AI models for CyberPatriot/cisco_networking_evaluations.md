# Frontier AI models on Cisco networking content (CCNA knowledge, IOS config, troubleshooting, Packet Tracer): evaluations as of 2026-12-15

Scope note: this file covers networking-specific evaluations only (CCNA/CCNP Q&A, IOS configuration synthesis/repair, network troubleshooting agents, topology-diagram reading). General cybersecurity and terminal/coding benchmarks are covered by other researchers. Model names below are written exactly as each source writes them. Several sources use different naming styles for the same vendor (e.g., "Claude 4.5 Opus" vs "Claude Opus 4.5").

## Q1. Which academic benchmarks evaluate LLMs on networking, and what are the latest results?

### Takeaway
No peer-reviewed benchmark scores current frontier models (GPT-6.x, Claude Opus 5.x, Gemini 4.x) on CCNA-style multiple-choice questions. The CCNA/CCNP MCQ benchmark that exists (Pro-QuEST, EACL 2026) tested only older models. The newest and most relevant evidence comes from agentic network-troubleshooting and configuration benchmarks. In NIKA/NetArena (arXiv v2, 9 Dec 2026), Claude Opus 5.5 and GPT-6.1-Sol tie for first, each solving 75.3% of tasks on all three trials (Pass3) with zero false alarms. In Cornetto (Apr 2026, Cisco IOS-style configs), GPT-5.2 (High) had the highest fix rate, Claude 4.5 Opus caused the fewest regressions, and no model fully resolved more than about 25% of scenarios.

### Cited Findings

**NIKA / "A Network Arena for Benchmarking AI Agents on Network Troubleshooting" (arXiv 2512.16381, v2 dated 09 Dec 2026). This is the most current evaluation found.**
- Design: 85 validated tasks (76 faults, 9 healthy networks) across nine network scenarios, emulated with Kathará and Containerlab. Agents get more than 30 MCP diagnostic tools, a budget of 100 requests, and 3 trials per task. The study covers 33 model-and-harness combinations. Router platforms are FRR, Cisco IOS XR, Nokia SR Linux, MikroTik RouterOS, and SONiC. Scoring covers detection, localization, root-cause analysis (RCA), Pass3 (solved on all 3 trials), and false alarms (FA) on healthy networks. — [arXiv 2512.16381](https://arxiv.org/html/2512.16381)
- Best-harness results (Det / Loc / RCA / Pass3 / FA, %):
  - Claude Opus 5.5 (VENETA "Ent. V" harness): 90.6 / 87.4 / 83.9 / 75.3 / 0.0
  - GPT-6.1-Sol (Codex): 92.9 / 90.8 / 83.7 / 75.3 / 0.0
  - GPT-6.2-Astra (Codex): 93.3 / 85.1 / 81.6 / 70.6 / 31.8
  - DeepSeek-V4-Pro (DeepSeek harness): 92.5 / 82.5 / 72.2 / 55.3 / 45.8
  - Qwen3.8-27B-FP8 (Ent. V): 74.9 / 66.5 / 59.2 / 43.5 / 15.4
  - Gemma-4-31B-IT (Claude Code): 87.5 / 44.2 / 31.7 / 10.6 / 63.0
  - TelecomGPT-R1 (Claude Code): RCA 24.6, Pass3 11.8
  - Source: [arXiv 2512.16381, Table 2](https://arxiv.org/html/2512.16381)
- Additional results from Table 6 (RCA / Pass3 / FA): Claude Opus 5.5 in Claude Code 76.7 / 63.5 / 19.2; Claude Sonnet 5.5 in Claude Code 73.4 / 58.8 / 3.7; GPT-6.1-Sol in Claude Code 72.6 / 61.2 / 46.2; GPT-6.1-Sol in a ReAct harness 68.5 / 51.8 / 25.9; GPT-6-Astra in Codex 67.3 / 48.2 / 14.3; GPT-6.2-Sol in Codex 66.9 / 44.7 / 52.0; Claude Haiku 5.5 in Claude Code 49.1 / 24.7 / 51.9; GPT-OSS-120B in Claude Code 26.8 / 8.2 / 37.0; GLM-4.7-Flash in Claude Code 11.2 / 1.2 / 76.0. — [arXiv 2512.16381](https://arxiv.org/html/2512.16381)
- 19 of the 33 agents raised false alarms on more than half of the healthy trials. Only Claude Opus 5.5 (Ent. V) and GPT-6.1-Sol (Codex) raised none. — [arXiv 2512.16381](https://arxiv.org/html/2512.16381)
- No Gemini or xAI Grok model appears in the NIKA tables I could read. — [arXiv 2512.16381](https://arxiv.org/html/2512.16381)

**Cornetto, "Benchmarking LLM-Driven Network Configuration Repair" (ETH Zurich NSG, arXiv 2604.22513, submitted 24 Apr 2026)**
- 231 misconfiguration scenarios on topologies of 20 to 754 nodes. Configurations are generated from a context-free-grammar template "for vendor-specific configurations (e.g., Cisco IOS)". Faults target eBGP, iBGP (including route reflection), OSPF and IS-IS (single and multi-area), redistribution, ACLs, route-maps, and static routes. Fixes are checked with formal and differential data-plane verification, not by an LLM judge. — [arXiv 2604.22513 PDF](https://arxiv.org/pdf/2604.22513)
- Table 2 (Fix score / Localization / Diagnosis / Regression (lower is better) / Success rate / $ per task):
  - GPT-5.2 (High): 57.8 / 76.5 / 76.8 / 8.6 / 25.5 / 0.16
  - Gemini 3 Flash: 55.4 / 73.7 / 70.2 / 11.3 / 24.2 / 0.04
  - Gemini 3 Pro: 47.2 / 70.9 / 66.7 / 13.9 / 18.6 / 0.18
  - GPT-5.1 (High): 45.4 / 60.7 / 65.6 / 5.3 / 22.9 / 0.11
  - Claude 4.5 Opus: 44.2 / 59.8 / 64.1 / 3.5 / 24.3 / 0.42
  - Claude 4.5 Sonnet: 37.2 / 58.1 / 60.6 / 5.4 / 17.3 / 0.28
  - GPT-5 mini (High): 33.9 / 57.5 / 58.3 / 12.8 / 16.9 / 0.02
  - Grok 4.1 Fast (Reasoning): 4.5 / 17.1 / 45.2 / 4.9 / 0.03
  - GPT-OSS-20B: 1.7 / 15.2 / 12.5 / 2.0 / 0.01
  - Source: [arXiv 2604.22513 PDF](https://arxiv.org/pdf/2604.22513)
- The authors' summary: models restore up to about 60% of network state on average, "the best-performing model successfully resolved only 25% of scenarios", performance degrades at scale and with noisy data, and models "often propose partial or unsafe solutions." Claude 4.5 Opus "is more conservative in its repairs, achieving a lower score of 44.2% but the lowest regression rate at 3.6%". The body text says 3.6% while the table shows 3.5, a minor inconsistency in the paper. — [arXiv 2604.22513 PDF](https://arxiv.org/pdf/2604.22513)
- In retrieval mode (the model chooses which config files to read), GPT-5 mini reached 82.6% recall of faulty routers. Gemini 3 Flash missed critical files (68.1% recall), and its fix score dropped 4.7 points. — [arXiv 2604.22513 PDF](https://arxiv.org/pdf/2604.22513)

**NetConfArena (arXiv 2608.23179, submitted 24 Aug 2026)**
- A closed-loop, emulator-backed benchmark. Agents configure vendor router images in GNS3 through vendor CLIs; the example transcripts use IOS-style syntax, but the paper does not name the vendor. It has 96 task templates covering RIP, BGP, OSPF, MPLS/LDP VPLS, and ACL-based route manipulation, with 480 instances and a cap of 20 turns. VLAN and NAT are not covered. — [arXiv 2608.23179](https://arxiv.org/html/2608.23179v1)
- Only open models were tested. Task pass rates (thinking off / thinking on): deepseek-v4-pro 85.2% / 73.8%; deepseek-v4-flash 65.6% / 79.4%; qwen3-32B 23.3% / 42.1%; qwen3-8B 4.6% / 9.4%. — [arXiv 2608.23179](https://arxiv.org/html/2608.23179v1)

**Pro-QuEST (EACL 2026 demo track; National University of Singapore with a Cisco co-author). This is the only CCNA/CCNP multiple-choice benchmark found.**
- Datasets: CCNA-Exam (400 expert exam-style questions), CCNA-Book (187), CCNA-GPT (165), CCNA-Gemini (148), CCNP-Exam (572), and CCNP-GPT/Gemini/Book sets. The metric is Jaccard accuracy over the selected answer options. — [Pro-QuEST, ACL Anthology](https://aclanthology.org/2026.eacl-demo.4.pdf)
- Models tested: Qwen3-4B, Qwen3-30B-A3B, Llama-3.1-8B, GPT-OSS-120B, GPT-4o, and Gemini-2.5-Flash. All are now outdated. "GPT-OSS-120B … closely outperforms GPT-4o and Gemini-2.5-Flash on all question types but one". "All LLMs uniformly under-perform on the Exam questions" compared with LLM-generated questions. Interpretation, Quantification, and Disjunctive question types were hardest, and smaller models were much worse. Exact per-model scores appear only in bar charts and could not be extracted from the PDF text. — [Pro-QuEST](https://aclanthology.org/2026.eacl-demo.4.pdf)
- Expert exam questions are harder than LLM-generated ones. "Easy" questions make up 10-16% of the Exam sets versus 30-40% of the LLM-generated sets. — [Pro-QuEST](https://aclanthology.org/2026.eacl-demo.4.pdf)

**Older or foundational benchmarks (labelled with dates; the models tested are outdated)**
- NetConfEval (KTH, 2024): translates natural-language intents into formal specifications, API calls, and routing configurations. It scores against static reference outputs, with no live closed loop. — [Red Hat Research summary](https://research.redhat.com/blog/publication/can-llms-facilitate-network-configuration/); [GitHub](https://github.com/NetConfEval/NetConfEval); characterization from [NetConfArena](https://arxiv.org/html/2608.23179v1)
- NetLLMBench validates generated configurations in an emulator but is not closed-loop. A 2026 paper also describes "NetLLMeval", which made more than 24,000 runs across 10 foundation models and found that open-weight models can match API models under the right conditions. I saw this only in a search snippet and did not verify it. — [NetConfArena](https://arxiv.org/pdf/2608.23179); [arXiv 2606.26960](https://arxiv.org/pdf/2606.26960)
- IETF NetConfBench draft (draft-cui-nmrg-llm-benchmark-02, 6 Jul 2026): 40 tasks spanning routing, QoS, and security on GNS3 with official vendor images and IOS-style examples. The draft defines a framework only and reports no model scores. — [IETF draft](https://www.ietf.org/archive/id/draft-cui-nmrg-llm-benchmark-02.html)
- "Can LLMs Understand Computer Networks? Towards a Virtual System Administrator" (arXiv 2404.12689, 2024): covered under Q4 (subnetting). The models tested are now outdated. — [arXiv 2404.12689](https://arxiv.org/pdf/2404.12689)

### Inferences
- NIKA is the closest proxy for Packet Tracer troubleshooting: find a misconfiguration with show commands, then fix it. On that task, Claude Opus 5.5 and GPT-6.1-Sol are statistically tied at the top as of Dec 2026, and GPT-6.2-Astra is close behind but has a high false-alarm rate. The harness matters a great deal. Opus 5.5 scored 75.3% Pass3 in one harness and 63.5% in Claude Code, and GPT-6.1-Sol scored 75.3% in Codex and 61.2% in Claude Code. A chat-interface user without tools will probably do worse than either figure.
- Cornetto tested the previous generation (GPT-5.2, Gemini 3, Claude 4.5), which has since been superseded. Its main lessons still apply: frontier models fix many faults but often break something else (regressions) and rarely produce a complete fix. Opus-class models were the most conservative.
- Gemini 3 Flash's strong Cornetto showing (fix score 55.4 at $0.04 per task) suggests Gemini is competitive on IOS-style config reasoning. However, no Gemini 3.x or 4.x model appears in the newer agentic benchmarks (NIKA, NetConfArena), so its current standing is unverified.
- The MCQ results suggest that real exam-style CCNA questions are meaningfully harder for LLMs than AI-generated practice questions. Students using AI-generated quizzes may overestimate both their own readiness and the model's reliability.

### Gaps
- No 2025-2026 study scores GPT-5.x/6.x, Claude Opus 4.6+/5.x, Gemini 3.x/4.x, or Grok 4.x/5 on CCNA 200-301-style MCQs or NetAcad-style quizzes. Pro-QuEST's exact per-model numbers are only in figures; its repository is linked as github.com/mouad157/Cisco-benchmark but I did not inspect it.
- No benchmark specifically covers the CCNA switching topics CyberPatriot emphasises: VLANs, trunking, STP, EtherChannel, HSRP, port security, DHCP snooping, NAT/PAT, or SSH hardening. The benchmarks found focus on routing (BGP, OSPF, IS-IS, RIP, MPLS) and ACLs.
- I could not obtain Gemini or Grok results from NIKA. The Cornetto Grok figure is for "Grok 4.1 Fast (Reasoning)" only, not a flagship Grok.

## Q2. Has anyone (Cisco, practitioners, YouTube, Reddit) tested current models on CCNA questions, IOS config generation, or Packet Tracer labs?

### Takeaway
Practitioner evidence is thin and mostly comes from vendors. The most transparent practitioner-style test found is a training institute's 50-task BGP benchmark on IOS-XE in GNS3 (June 2026): Claude 4.8 Sonnet passed 43/50, GPT-5 41/50, and Gemini 3.5 Flash 38/50. It used a single run, and the publisher sells training. No rigorous public test of any model on actual Packet Tracer labs was found. Packet Tracer claims come mainly from NetPilot, a vendor selling a competing AI/Packet Tracer product.

### Cited Findings
- **Networkers Home "Claude 4.8 vs GPT-5 vs Gemini 3.5 BGP Config Benchmark" (30 June 2026).** 50 standardised BGP tasks with first-attempt scoring and the same prompts for every model. Target was IOS-XE 17.9.4 in a GNS3 container. A task passed only if it was syntactically valid, semantically correct (checked with `show ip bgp` / `show route`), and passed a 10-item operational-safety checklist. Results: Claude 4.8 (Sonnet) 43/50 (86%), GPT-5 41/50 (82%), Gemini 3.5 Flash 38/50 (76%). Retries raised all three to roughly 46-48/50. — [Networkers Home](https://www.networkershome.com/blog/claude-vs-gpt-vs-gemini-bgp-config-benchmark-2026/)
  - Rigor caveats: single run, no published prompts or outputs, no model version IDs, no statement on blind grading, and the publisher is a Bangalore network-training institute promoting its own courses. It also compares a "Flash" Gemini against flagship models, and a 2-task gap is within noise. — [Networkers Home](https://www.networkershome.com/blog/claude-vs-gpt-vs-gemini-bgp-config-benchmark-2026/)
  - Reported failures: GPT-5 produced IOS-XR syntax for EVPN address-family ordering on an IOS-XE target. Claude 4.8 misplaced a regex quantifier in an AS-path ACL and used the wrong syntax for multi-community AND logic. Gemini 3.5 Flash wrote valid but semantically wrong community-list logic and missed confederations. All three hallucinated intermediate steps when asked to explain. — [Networkers Home](https://www.networkershome.com/blog/claude-vs-gpt-vs-gemini-bgp-config-benchmark-2026/)
- **NetPilot "ChatGPT for Cisco Packet Tracer: Does It Help?" (published 23 Apr 2026, updated 8 Dec 2026). Vendor source.** It claims about half of pasted ChatGPT commands work in Packet Tracer. The rest return `% Invalid input detected at '^' marker`, or are accepted but have no effect. ChatGPT reportedly suggests fixes for problems the user doesn't have, because it cannot see the .pkt state. The post says Claude Sonnet 4.6 is "typically stronger" at spotting logical config errors when they are described precisely, and Gemini (2.5 Pro named) is better at reading pasted diagram screenshots. No ChatGPT version is given. The only stated methodology is "tested hundreds of PT scenarios in-house", with no protocol, counts, or pass rates. — [NetPilot blog](https://www.netpilot.io/blog/chatgpt-vs-netpilot-packet-tracer)
- **NetPilot "Best AI for Cisco Packet Tracer: 5 Ranked" (4 Apr 2026, updated 8 Dec 2026).** It ranks its own product first, names no specific general-model versions, and gives no test data. — [NetPilot](https://www.netpilot.io/blog/best-ai-tools-for-packet-tracer)
- **Cisco Learning Network "Interviewing AI for a Senior Network Engineer Position"** (posted about mid-2025, roughly 510 days before the search; ChatGPT version unspecified). In a simulated interview, ChatGPT gave wrong information about IS-IS adjacencies but compared routing protocols well. This is an anecdote, and I saw only a search snippet. — [Cisco Learning Network](https://learningnetwork.cisco.com/s/blogs/a0DKd00006H5W1LMAV/interviewing-ai-for-a-senior-network-engineer-position)
- **Community Packet Tracer + AI tooling (not evaluations):**
  - kiskander/pt-mcp-server is an MCP server that lets Claude Desktop or Claude Code drive a running Packet Tracer 9.0.1 session, aimed at CCNA students. It "cannot read the answers or score of a graded activity." — [GitHub](https://github.com/kiskander/pt-mcp-server)
  - Mats2208/MCP-Packet-Tracer generates, validates, and deploys topologies from natural language (OSPF, EIGRP, RIP, DHCP) through Packet Tracer's Extensions API. — [GitHub](https://github.com/Mats2208/MCP-Packet-Tracer)
- **Reddit (r/ccna, r/networking):** two searches returned no threads that systematically compare current models on CCNA content. Generic "best AI for studying" blogs (e.g., benchlm.ai, aitoolsbakery) offer non-CCNA-specific or untested rankings. — [benchlm.ai](https://benchlm.ai/blog/posts/best-ai-for-students); [aitoolsbakery](https://aitoolsbakery.com/blog/best-ai-ccna-exam-prep/)

### Inferences
- The available practitioner data point slightly favours Claude (Sonnet-class) for IOS config correctness, but the evidence is weak: one vendor-run, single-run, 50-task BGP test. BGP is also CCNP-level and outside CyberPatriot's core topics.
- The recurring practitioner theme is that general chatbots cannot see the live device or .pkt state, so they guess. Tool-connected setups (MCP into Packet Tracer, or pasting full `show running-config` and `show ip interface brief` output) address the main weakness the NIKA paper identifies: failing to gather the key evidence.
- Competition rules on AI use and on automation tools like Packet Tracer MCP servers are out of scope here. The report writer should cross-check them against the CyberPatriot rules research.

### Gaps
- No rigorous public test (known sample size, published prompts, multiple runs) of any current model on Packet Tracer labs or NetAcad quizzes.
- No credible YouTube methodology found in this pass. I did not search YouTube specifically.
- No Reddit threads with systematic comparisons surfaced.

## Q3. Does Cisco offer its own AI assistant or model relevant to students?

### Takeaway
Cisco has a networking-tuned model, the "Deep Network Model", used inside its enterprise products, and an open-weight security model, Foundation-sec-8B. Neither is presented as a NetAcad student tutor. I found no official AI assistant built into NetAcad or Packet Tracer 9.x. Cisco's accuracy claims for the Deep Network Model are vendor-reported and lack published baselines.

### Cited Findings
- Cisco Deep Network Model: Cisco says it is "purpose built intelligence for networking," trained on Cisco U courseware and CCIE-level material. Sources disagree on training size: one Cisco blog says nearly 100 million tokens, and another blog and a services deck say over 40 million tokens plus thousands of expert-annotated reasoning traces. — [Cisco blog](https://blogs.cisco.com/ai/cisco-deep-network-model-overview); [Cisco Services deck](https://www.cisco.com/c/dam/en_us/training-events/events/engage-tech-days/2025/harnessing-ai-innovation-cisco-services-perspective.pdf)
- Cisco's claimed result: about 20% better than general-purpose models on a 590-question CCIE-style multiple-choice set. Baselines were GPT-4o, GPT-4o mini, Llama, and Gemma (May 2025 deck), and later GPT-5, GPT-OSS-120B, Llama, and Gemma (Oct 2025 deck). The materials do not say whether the 20% is relative or absolute, give no baseline scores, and do not publish the question set. — [Cisco Live 2025 deck](https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2025/pdf/CENAPP-1019.pdf); [Cisco agentic ops deck](https://www.cisco.com/c/dam/en_us/training-events/events/engage-tech-days/2025/empowering-network-engineers-the-adoption-of-agentic-ai-in-network-operations.pdf); [Cisco blog](https://blogs.cisco.com/ai/cisco-deep-network-model-overview)
- Foundation-sec-8B is an open-weight (Apache 2.0) cybersecurity model built on Llama 3.1 8B by Cisco's Foundation AI. Instruct and Reasoning variants exist, and Foundation-Sec-1.1-8B-Instruct is in production in Cisco Identity Intelligence. It is a security model, not a CCNA/IOS model. — [Hugging Face model card](https://huggingface.co/fdtn-ai/Foundation-Sec-8B); [Cisco blog](https://blogs.cisco.com/ai/foundation-sec-8b); [The Register, 17 Dec 2025](https://www.theregister.com/2025/12/17/cisco_foundation_model_indentity_intelligence/)
- NetAcad: Cisco reports the Academy reached 28 million students as of FY2026 and offers AI courses (Introduction to Modern AI and others). The search found no official NetAcad or Packet Tracer AI tutor. — [Cisco Learning blog, International Day of Learning 2026](https://blogs.cisco.com/learning/international-day-of-learning-2026); [Cisco UK&I blog](https://gblogs.cisco.com/uki/cisco-networking-academy-is-making-ai-education-accessible-for-all/)
- A third-party blog says the upcoming CCNA v2.0 blueprint may require candidates to evaluate output and recommendations from agentic AI or network assistants. This is not confirmed from a Cisco primary source here. — [joaoqueiros.com](https://www.ai.joaoqueiros.com/blog/ccna-ai-era-networkchuck-2027-exam-refresh)
- Pro-QuEST, the CCNA/CCNP MCQ benchmark, has a Cisco co-author (Mohammed Hamzeh, Cisco Systems, Austin). Its stated motivation is Cisco choosing models for product-knowledge tasks. — [Pro-QuEST](https://aclanthology.org/2026.eacl-demo.4.pdf)

### Inferences
- For a CyberPatriot student, Cisco's own models are effectively unavailable as a study or lab tool. The Deep Network Model is embedded in enterprise products, and Foundation-sec is a security model. The practical choice is between general frontier assistants.
- Cisco's "20% better" claim, even if accurate, was measured against GPT-4o and GPT-5-era baselines and tells us nothing about GPT-6.x or Claude Opus 5.x.

### Gaps
- Whether the Deep Network Model or Cisco AI Assistant is accessible to NetAcad or Cisco U learners (e.g., as a tutor) could not be confirmed. The search returned nothing on a Cisco U AI learning assistant.
- Packet Tracer 9.x release notes were not checked for any built-in AI feature.

## Q4. Known failure modes (subnetting math, IOS syntax/version confusion, hallucinated commands, Packet Tracer gaps): which models handle them best?

### Takeaway
The best-documented failure modes are vendor-CLI syntax errors (5-10% of commands even for frontier models on IOS XR / SR Linux), platform-dialect confusion (IOS-XR syntax on an IOS-XE target), regressions from overreaching fixes, changing task-specified parameters such as addresses, and not collecting the key show-command evidence. Opus-class Claude models appear the most conservative (fewest regressions, zero false alarms for Opus 5.5 in one harness). No current study measures subnetting accuracy, and Packet Tracer's IOS-subset gaps are documented only by a vendor.

### Cited Findings
- **CLI syntax errors:** In NIKA, agents make 5-10% syntax errors on IOS XR and SR Linux "even for frontier models". Smaller models are worse; Qwen3.8-27B had 24.0% failed commands on SR Linux. — [arXiv 2512.16381](https://arxiv.org/html/2512.16381)
- **Rejected commands by model:** In NetConfArena, the error-action (rejected-command) rate was 45.5% for qwen3-8B and 2.0% for deepseek-v4-pro, both without thinking. — [arXiv 2608.23179](https://arxiv.org/html/2608.23179v1)
- **Other NetConfArena failure modes:**
  - Knowledge deficiency, such as using a BGP/OSPF-style workaround instead of RIP's interface-level summary command.
  - Unproductive hesitation: re-verifying without making progress.
  - Premature abandonment: deepseek-v4-pro with thinking submitted early 7.9% of the time.
  - Specification deviation: changing task-given addresses or parameters.
  - Source: [arXiv 2608.23179](https://arxiv.org/html/2608.23179v1)
- **Missing evidence:** This was the most common cause of failed diagnoses in NIKA. Trials that captured the key evidence passed 67.9% of the time versus 12.0% when it was missing. Runtime and transient faults were hardest; configuration and control-plane faults were handled better. — [arXiv 2512.16381](https://arxiv.org/html/2512.16381)
- **Regressions and partial fixes:** In Cornetto, the highest fix-rate model (GPT-5.2 High, 57.8) had an 8.6% regression rate. Claude 4.5 Opus had the lowest at 3.5-3.6%. Gemini 3 Pro had the highest among frontier models at 13.9%. With a single fault, models sometimes miss the issue entirely or hallucinate faults. With many faults, they stop at a partial diagnosis. — [arXiv 2604.22513](https://arxiv.org/pdf/2604.22513)
- **Platform/dialect confusion:** GPT-5 emitted IOS-XR syntax on an IOS-XE target. All tested models (Claude 4.8 Sonnet, GPT-5, Gemini 3.5 Flash) hallucinated intermediate steps in explanations. — [Networkers Home, Jun 2026](https://www.networkershome.com/blog/claude-vs-gpt-vs-gemini-bgp-config-benchmark-2026/)
- **Subnetting / IP math (2024, outdated models):** Models handled single-IP questions fairly well but struggled with subnet questions. ChatGPT-3.5 wrongly concluded that two hosts were on different subnets, apparently pattern-matching instead of computing. Answers varied between runs, so each question was repeated 10 times. — [arXiv 2404.12689](https://arxiv.org/pdf/2404.12689); [TU Delft repository copy](https://repository.tudelft.nl/file/File_79ad86c8-b65b-426c-b02b-6cd5ede9d9a2)
- **Packet Tracer IOS subset (vendor claims, unverified):** The NetPilot blog's specific examples:
  - `ip ospf message-digest-key 1 md5 …` is accepted, but MD5 behaviour "differs subtly".
  - `area 0 authentication message-digest` is not always honoured at adjacency time.
  - `show ip ospf database external` output is truncated.
  - `deny tcp any any established` has simplified stateful behaviour.
  - `passive-interface default` / `no passive-interface` works in current PT but not in older course PT versions.
  - OSPF authentication, advanced ACLs, MPLS, VRFs, and BGP route reflectors are listed as areas where AI suggestions may not match PT.
  - Source: [NetPilot blog](https://www.netpilot.io/blog/chatgpt-vs-netpilot-packet-tracer)
- **Multi-device state (vendor claim):** General LLMs "lose track of state across a complex topology," causing IP addressing conflicts, and give no validation that configs work. — [NetPilot](https://www.netpilot.io/blog/best-ai-tools-for-packet-tracer)

### Inferences
- For CyberPatriot-style Packet Tracer tasks, where exact addresses, interface names, and hardening settings are graded, the most dangerous failure modes are specification deviation and regressions. Opus-class Claude models have the best documented regression and false-alarm profile (Cornetto 2026; NIKA Dec 2026), with GPT-6.1-Sol in Codex matching Opus 5.5 on false alarms.
- Dialect confusion (IOS vs IOS-XE vs IOS-XR vs NX-OS) is a known risk for every model. Prompts should state "Cisco IOS 15.x as implemented in Packet Tracer 8.x/9.x," and output should be checked against `?` help in Packet Tracer.
- Subnetting: no current evidence exists. Modern reasoning models are generally much better at arithmetic than ChatGPT-3.5, but there is no 2026 networking-specific measurement, so treat AI subnetting answers as unverified unless checked with a calculator or a code tool. This is an inference, not a measured result.

### Gaps
- No 2025-2026 study measures subnetting or VLSM accuracy (IPv4 or IPv6) for current models.
- No independent list of commands Packet Tracer does not support, or of model error rates specifically in Packet Tracer.
- No study compares hallucinated-IOS-command rates across GPT-6.x, Claude 5.x, Gemini 4.x, and Grok on the same CCNA-level tasks.

## Q5. Can current models read screenshots or diagrams of network topologies?

### Takeaway
Current frontier vision models identify devices in diagrams very well, with node F1 around 97% for Claude Opus 5 and GPT-5.6. They are much weaker at recovering every link correctly in real-world network diagrams: GPT-5.6 reached 68.7% edge F1 on 108 real network diagrams (Oct 2026). Expect a model to misread or miss roughly one link in three on a cluttered Packet Tracer screenshot, and give it typed link/interface lists where possible.

### Cited Findings
- **Knossos and Ariadne (Rutgers/NEC Labs/Meta, arXiv 2610.04721, 3 Oct 2026, under review).** Benchmark of 19,200 synthetic diagrams in six domains, including a "Network" domain with routers, gateways, switches, hubs, firewalls, VPNs, IDS/IPS, servers, and subnets. It is evaluated externally on TopoBench-180, of which 108 diagrams are network diagrams. — [arXiv 2610.04721](https://arxiv.org/pdf/2610.04721)
  - Closed-source models tested: GPT-4o, GPT-5.6, and Claude Opus 5.
  - Node F1: Claude Opus 5 97.4%, GPT-5.6 96.8%.
  - Synthetic edge extraction: GPT-5.6 had 81.1% average edge F1 on Knossos, "substantially outperforming all direct open-source VLMs."
  - Real-world diagrams (TopoBench-180): "closed-source VLMs show the strongest generalization, with Claude Opus 5 reaching 81.2% on Web-style diagrams and GPT-5.6 reaching 68.7% on Network-style diagrams."
  - Accuracy falls with denser connectivity, cross-links, intersecting connectors, and multi-link diagrams.
  - Source: [arXiv 2610.04721](https://arxiv.org/pdf/2610.04721)
- **ReGeNet (arXiv 2611.36629, 26 Nov 2026).** Multimodal intent-based networking benchmark built from GNS3Vault certification-style labs, mostly Cisco: zone-based firewall, time-based ACL, role-based CLI, DMZ, and similar. It has 10 scenarios, each rendered nine ways (GNS3, PowerPoint, or hand sketch, each in normal, no-edge-label, and messy layouts). — [arXiv 2611.36629](https://arxiv.org/html/2611.36629)
  - Nine models were tested, all older generation. Named ones include GPT-4.1-mini, o4-mini, Gemini-2.5-Flash, and Llama 3.2 11B Vision.
  - o4-mini and GPT-4.1-mini averaged above 0.94 on topology understanding (DL_Score), even on messy paper sketches.
  - Llama 3.2 11B produced invalid topology JSON 84% of the time.
  - Accuracy drops sharply at about 150 nodes for o4-mini, 200 for GPT-4.1-mini, and 500 for Gemini-2.5-Flash.
  - Low-resolution images and overlapping edges degraded link detection.
  - Source: [arXiv 2611.36629](https://arxiv.org/html/2611.36629)
- **GeNet (arXiv 2407.08249, 2024; GPT-4, outdated).** Mean topology-understanding score (TIUS) was 0.73 on the hardest messy-layout paper sketches. Text labels on edges improved understanding. — [arXiv 2407.08249](https://arxiv.org/html/2407.08249v1)
- **Vendor anecdote:** NetPilot claims Gemini is better than ChatGPT and Claude at using diagrams from pasted screenshots. No data is given. — [NetPilot](https://www.netpilot.io/blog/chatgpt-vs-netpilot-packet-tracer)

### Inferences
- Packet Tracer logical-view screenshots are fairly clean: icons with labels, and port labels optional. They probably fall between the synthetic and real-world difficulty of these benchmarks. A model will reliably name the devices but may mis-assign which interface connects to which. Turning on "Always show port labels" in Packet Tracer and pasting `show cdp neighbors` / `show ip interface brief` text alongside the screenshot should reduce errors (GeNet found edge labels help).
- Between GPT-5.6 and Claude Opus 5, the evidence is split by diagram type: GPT-5.6 was stronger on network-style diagrams and Opus 5 on web-style. No Gemini 3.x/4.x or Grok results on network-diagram extraction were found.

### Gaps
- No benchmark specifically uses Packet Tracer screenshots.
- No current results for Gemini 3.x/4.x, Grok, or GPT-6.x on network topology images.
- The ReGeNet per-model scores beyond the top two, and its full list of nine models, were not in the readable text.

## Q6. Synthesis: which current models do best on networking tasks relevant to the CyberPatriot Cisco challenge?

### Takeaway
On the newest and most rigorous evidence (NIKA, Dec 2026), Claude Opus 5.5 and OpenAI GPT-6.1-Sol are co-leaders for agentic network troubleshooting, and Claude Sonnet 5.5 is a strong cheaper tier. In earlier 2026 IOS config-repair testing (Cornetto, April), OpenAI GPT-5.2 led on fix rate, Gemini 3 Flash was close at much lower cost, and Claude 4.5 Opus was the safest. Grok (4.1 Fast) and small open models performed poorly; DeepSeek-V4-Pro is the strongest open model. No current evidence directly measures CCNA MCQ accuracy, subnetting, or Packet Tracer labs.

### Cited Findings
- Agentic troubleshooting, Dec 2026, Pass3 with best harness:
  - Claude Opus 5.5: 75.3%
  - GPT-6.1-Sol: 75.3%
  - GPT-6.2-Astra: 70.6%
  - Claude Sonnet 5.5 (Claude Code): 58.8%
  - DeepSeek-V4-Pro: 55.3%
  - Claude Haiku 5.5: 24.7%
  - GPT-OSS-120B: 8.2%
  - Source: [arXiv 2512.16381](https://arxiv.org/html/2512.16381)
- Config repair, Apr 2026, success rate (fully correct without regressions):
  - GPT-5.2 (High): 25.5%
  - Claude 4.5 Opus: 24.3%
  - Gemini 3 Flash: 24.2%
  - GPT-5.1 (High): 22.9%
  - Gemini 3 Pro: 18.6%
  - Claude 4.5 Sonnet: 17.3%
  - Grok 4.1 Fast (Reasoning): near 0
  - Source: [arXiv 2604.22513](https://arxiv.org/pdf/2604.22513)
- Open models in closed-loop CLI configuration (Aug 2026): deepseek-v4-pro 85.2% task pass rate with thinking off. — [arXiv 2608.23179](https://arxiv.org/html/2608.23179v1)
- Diagram reading (Oct 2026): GPT-5.6 and Claude Opus 5 lead; GPT-5.6 reached 68.7% edge F1 on real network diagrams. — [arXiv 2610.04721](https://arxiv.org/pdf/2610.04721)
- Practitioner BGP/IOS-XE test (Jun 2026, vendor, single run): Claude 4.8 Sonnet 86%, GPT-5 82%, Gemini 3.5 Flash 76%. — [Networkers Home](https://www.networkershome.com/blog/claude-vs-gpt-vs-gemini-bgp-config-benchmark-2026/)

### Inferences
- For CyberPatriot use (CCNA-level IOS, troubleshooting via show commands, hardening), the top tier as of mid-Dec 2026 is Claude Opus 5.5 and GPT-6.1-Sol (or the GPT-6.x model actually available in a student's plan). The evidence does not separate them. Claude has a slight edge on "do no harm" behaviour (fewest regressions in Cornetto for 4.5 Opus; zero false alarms for Opus 5.5 in one harness), which matters when a wrong change costs points.
- Gemini is under-evaluated rather than shown to be weak. Gemini 3 Flash was near the top in April 2026 config repair, but no Gemini 3.x/4.x data exists in the Dec 2026 agentic benchmarks.
- Grok: the only data point (Grok 4.1 Fast Reasoning, April 2026) is very poor, but it is a low-cost variant. There is no evidence on flagship Grok models for networking.
- None of these benchmarks match CyberPatriot's switching-heavy CCNA scope (VLANs, STP, EtherChannel, HSRP, port security, NAT/PAT, DHCP snooping, IPv6), so the rankings extrapolate from routing- and BGP-heavy tasks.
- The harness and tool access matter about as much as the model: a 10-14 point Pass3 swing for the same model across harnesses in NIKA. A model that can run show commands (or is given full show output) will do much better than one guessing from a description.

### Gaps
- There is no head-to-head of GPT-6.x vs Claude Opus 5.5 vs Gemini 4.x vs Grok on CCNA quizzes or Packet Tracer labs.
- There is no evaluation of consumer chat tiers ($20 plans) as opposed to API models with tool harnesses.
- It is unclear which exact OpenAI model names in NIKA (GPT-6.1-Sol, GPT-6.2-Astra, GPT-6.2-Sol) correspond to what is offered in ChatGPT consumer plans. Another researcher covering model lineups should reconcile this.
