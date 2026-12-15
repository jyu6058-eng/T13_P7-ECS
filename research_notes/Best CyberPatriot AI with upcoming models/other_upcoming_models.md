# Upcoming / unreleased models from OpenAI, xAI and open-weight labs (Meta, DeepSeek, Moonshot, Qwen, Zhipu/Z.ai, Mistral), as of Dec 15, 2026

Scope: non-Anthropic, non-Google labs only. Everything was searched or fetched on Dec 15, 2026 unless another date is given. Labels: **[OFFICIAL]** = vendor page, vendor changelog, vendor Hugging Face repo, or vendor social post; **[PRESS]** = established outlet (CNBC, Reuters, Notebookcheck, Axios, Yicai); **[SECONDARY]** = blogs, trackers, SEO/reseller sites; **[CEO CLAIM]** = Musk/exec statements relayed by press; **[RUMOR/SPECULATION]** = countdown sites, fan teasers, unnamed sources; **[SINGLE-SOURCE]** = only one source found.

Hugging Face check (OFFICIAL, Dec 15, 2026): I queried the Hugging Face API (`/api/models?author=<org>&sort=createdAt`) for each lab's newest public repos. Results: Qwen/Qwen4-35B-A3B (repo created 2026-12-03); moonshotai/Kimi-K3.1-Pro (2026-11-02); zai-org/GLM-5.3 (2026-08-25, newest GLM repo; no GLM-5.4 or GLM-5.5 repo); deepseek-ai/DeepSeek-V4.1-Flash-1214 (2026-12-12); openai/privacy-filter (2026-04-17; newest LLM repos are still gpt-oss-120b/20b from 2025-08-04); mistralai/Mistral-Multimodal-Embed-1B (2026-11-18) and Mistral-Large-4-1T-A52B-NVFP4 (2026-10-15). "createdAt" is when the repo was created, which can be before it went public. — [Hugging Face API, e.g. huggingface.co/Qwen](https://huggingface.co/Qwen); [huggingface.co/moonshotai](https://huggingface.co/moonshotai); [huggingface.co/zai-org](https://huggingface.co/zai-org); [huggingface.co/deepseek-ai](https://huggingface.co/deepseek-ai); [huggingface.co/openai](https://huggingface.co/openai); [huggingface.co/mistralai](https://huggingface.co/mistralai)

---

## 1. Which upcoming models have been officially announced or previewed (with dates), and which are only leaked or rumored?

### Takeaway
As of Dec 15, 2026, **only one unreleased model from these labs is formally announced: OpenAI's GPT-6.2 Cyber** (announced Dec 1, 2026, "coming soon"). It is gated to vetted security organizations and is out of reach for $20 or free users. Every other "next" model has no vendor date. Grok 4.8 has only Musk statements and reports of limited testing. Grok 5 has only Musk statements. GLM-5.5 has a vague official "ready soon" teaser plus a press report of a December target that Reuters says could slip to Q1 2027. Smaller Qwen4 open models are officially promised "soon." DeepSeek V5 and Kimi K4 are 2027 rumors. No GPT-6.4, GPT-7, gpt-oss successor, next Muse model or next Mistral chat flagship was found.

### Cited Findings

**OpenAI**
- **GPT-6.2 Cyber: announced Dec 1, 2026 at AWS re:Invent, not yet released.** OpenAI says it is "coming soon to Bedrock, with stronger performance on cyber tasks and more efficient token use." No benchmarks, price, model ID or release date were published. Its predecessor **GPT-6 Cyber** was announced Nov 5, 2026. [SECONDARY citing OpenAI's re:Invent post / X post; I did not retrieve the OpenAI primary post] — [DataCamp](https://www.datacamp.com/blog/gpt-6-2-cyber-openai); [Apidog, Dec 2, 2026](https://apidog.com/blog/how-to-access-gpt-6-2-cyber/)
- As of Dec 2, 2026, OpenAI's pricing and API docs still list `gpt-6-cyber` as the top Daybreak Red model, and GPT-6.2 Cyber has no published API model ID. On Bedrock, GPT-6 Cyber is available and GPT-6.2 Cyber is "coming soon." [SECONDARY citing OpenAI/AWS docs] — [Apidog](https://apidog.com/blog/how-to-access-gpt-6-2-cyber/)
- **The official OpenAI Model Release Notes (Oct 14 – Dec 11, 2026) contain no "coming soon" or "in the coming weeks" statement about any future model.** They contain no GPT-6.4, GPT-7, new Luna/Terra, GPT-6.2 Cyber, or gpt-oss entry. The latest entries are GPT-6.3 Astra in the API and Healthcare configurations (both Dec 11). [OFFICIAL] — [OpenAI Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes)
- **One dated, official forward-looking item:** "We're targeting December 23 to retire GPT-5.6 Sol in Chat" (Nov 23, 2026 entry). GPT-5.6 Sol and Terra also leave Work and Codex, while GPT-5.6 Luna stays. "GPT-5.6 Sol will remain available after December 23 through Daybreak Blue." [OFFICIAL] — [OpenAI Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes)
- **CNBC's Dec 11, 2026 GPT-6.3 Astra story mentions no upcoming model.** It notes that GPT-6.2 Astra launched about a month earlier and disappointed users, and quotes Altman: "Clearly, there was stuff people didn't like about 6.2." It also notes OpenAI is preparing for an IPO widely expected in 2027. [PRESS] — [CNBC](https://www.cnbc.com/amp/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html)
- **GPT-6.4 / GPT-7:** no announcement, leak or credible press report was found in searches on Dec 15, 2026. [Absence of evidence; see Gaps]
- **Pre-launch "Astra Next" routing:** before GPT-6.3 Astra launched, tester @legit_api reported that some Codex users were being routed to an unannounced model he called "Astra Next" (possibly GPT-6.3 Astra). OpenAI did not confirm it, and it appears to have been GPT-6.3 Astra, which launched Dec 11. [SECONDARY / LEAK] — [TestingCatalog](https://www.testingcatalog.com/openai-routes-some-codex-users-to-gpt-6-3-astra/)
- **gpt-oss successor:** OpenAI has announced none. OpenAI's newest Hugging Face LLM repos are still gpt-oss-120b and gpt-oss-20b (Aug 4, 2025), plus gpt-oss-safeguard (Sep 2025). Since then it has posted only non-chat repos (circuit-sparsity, Dec 2025; privacy-filter, Apr 17, 2026). Mid-2026 analyses also found "no public roadmap, announcement or commitment" for a successor. [OFFICIAL HF data + SECONDARY] — [huggingface.co/openai](https://huggingface.co/openai); [GladLabs](https://www.gladlabs.io/posts/more-than-a-year-after-gpt-oss-openai-has-no-succe-b4cb6894); [FrankX](https://www.frankx.ai/blog/gpt-oss-analysis-2026)

**xAI (Grok 4.8, Grok 4.9, Grok 5)**
- **Official status (fetched Dec 15, 2026):** xAI's API release notes have no Grok 4.8, 4.9 or 5 entry. The highest-numbered LLM listed is Grok 4.7 (Sep 2026). The latest entries are grok-build-0.1 end of life (Nov 19, 2026) and Grok Voice 3.0 (Oct). [OFFICIAL] — [xAI/Grok API release notes](https://docs.grok.com/docs/release-notes)
- Grok 4.7 was released Sep 21, 2026 and is the current stable release. [SECONDARY/encyclopedic] — [Wikipedia: Grok (chatbot)](https://en.wikipedia.org/wiki/Grok_(chatbot))
- **Grok 4.8 timeline, all from Musk posts relayed by press and blogs [CEO CLAIM]:**
  - **Sep 14, 2026:** Musk named Grok 4.8 as a 2.5-trillion-parameter model due to finish training that week; Grok 4.9 and Grok 5 were named as later steps, with no dates. — [AIToolsRecap, Dec 10, 2026](https://aitoolsrecap.com/Blog/grok-4-8-release-date)
  - **Nov 10, 2026:** pre-training complete. "Now, 4.8 is in RL and the evals are starting to climb." "We have dumped JAX/SGLang and rewritten the entire RL and inference stack from scratch in C/C++." Musk called it "not yet incredible." A soft rollout to "some users later this week" (Grok Bot users) was promised. [PRESS] — [Minute Mirror, Nov 10, 2026](https://minutemirror.com.pk/musk-says-grok-4-8-pre-training-complete-reinforcement-learning-under-way-658864/)
  - **Nov 17, 2026:** Musk reportedly said it needed "another week or two of polish before general release." That window passed around Dec 1 with no launch. [SECONDARY; AIToolsRecap cites no source for this quote] — [AIToolsRecap](https://aitoolsrecap.com/Blog/grok-4-8-release-date); [Emergent](https://emergent.sh/news/grok-4-8-release-date)
  - **Nov 19, 2026:** Grok 4.8 is "several different model variants in beta," and xAI had not chosen which one ships widely. — [AIToolsRecap](https://aitoolsrecap.com/Blog/grok-4-8-release-date)
- **Reports of limited testing:** Gate News (Dec 8, 2026) says Grok 4.8 went to "a carefully selected group of users" starting in November. Big Hat Group (Dec 13, 2026) cites "several reports" of limited testing among some Grok users and adds that "Preview access is not general availability." Neither names a tier or gives a source. [SECONDARY] — [Gate News](https://www.gate.com/news/detail/grok-48-enters-limited-testing-with-25-trillion-parameters-26147984); [Big Hat Group](https://www.bighatgroup.com/blog/xai-weekly-2026-12-07/)
- **The "Dec 9, 2026" Grok 4.8 date was a fan-made teaser poster, not from xAI.** [SECONDARY, multiple agreeing] — [Gate News](https://www.gate.com/news/detail/grok-48-enters-limited-testing-with-25-trillion-parameters-26147984); [AIToolsRecap](https://aitoolsrecap.com/Blog/grok-4-8-release-date)
- **Countdown sites list Grok 4.8 for Dec 26, 2026.** [RUMOR/SPECULATION; from the earlier research pass] — [LLM Countdowns](https://waifuai.github.io/llm-countdowns/)
- **Grok 5 (no official date):** [CEO CLAIM via SECONDARY trackers] — [MindStudio](https://www.mindstudio.ai/blog/grok-5-release-date-specs); [Sumus](https://sumus.ai/blog/grok-5-release-date); [Izzedo](https://www.izzedo.chat/blog/grok-5); [Whizi](https://whizi.io/resources/grok-5/)
  - Musk's targets have repeatedly slipped: before end of 2025 (said Aug 2025), then early 2026 (Nov 2025), then "should be out before the end of this year" (SpaceX earnings call, early Aug 2026).
  - On Nov 10, 2026 he said it "should exceed Opus 5.5 and maybe that happens in 2 or 3 months." That points to roughly mid-Jan to mid-Feb 2027 by arithmetic, but it is not a date.
  - Parameter claims conflict: about 6T (attributed to Musk) vs 2.1T on another site.
  - An earlier pass found a prediction market at 8.5% odds of a release by the end of 2026. — [Geotoolbox](https://geotoolbox.ai/blog/grok-5)

**Zhipu / Z.ai (GLM-5.5)**
- **Official tease (Nov 23, 2026):** Z.ai's GLM-5.4 blog refers to "our next, significantly larger model" and says "It will be ready soon." It does not name GLM-5.5. [OFFICIAL, quoted by Penchan] — [Z.ai GLM-5.4 blog](https://z.ai/blog/glm-5.4); [Penchan, Dec 7, 2026](https://penchan.co/en/ai/glm-5-5/)
- **Yicai (Nov 23, 2026):** Zhipu management expects a flagship GLM-5.5 in December with about 3 trillion parameters, about four times the current 745B base. This is management expectation, not a launch announcement. [PRESS] — [Yicai](https://www.yicai.com/news/103450247.html), via [Penchan](https://penchan.co/en/ai/glm-5-5/)
  - A KuCoin flash headline instead says "300B GLM-5.5 expected in December." This conflicts with Yicai's 3T and is likely a translation error; I did not verify it. — [KuCoin](https://www.kucoin.com/news/flash/zhipu-to-launch-glm-5-4-with-70b-parameters-next-week-300b-glm-5-5-expected-in-december)
- **Reuters (Nov 26, 2026), citing anonymous sources:** new US computing restrictions "could push its launch into the first quarter of 2027 or later." Z.ai did not comment. [PRESS, anonymous sources] — [Reuters](https://www.reuters.com/world/china/us-chip-curbs-distillation-crackdown-threaten-chinese-ai-model-development-2026-11-26/)
- **Pushback:** per Kuaikeji (Nov 26), Zhipu executive Yang Haoyi posted on WeChat Moments that the leaked news was fake. This is a personal post, and I did not verify it. A KongchangAI piece says Z.ai clarified that GLM-5.5 "is not delayed" and the December plan is unchanged. That claim traces to a secondhand Hacker News discussion. [SECONDARY, unverified] — [MyDrivers/Kuaikeji](https://news.mydrivers.com/1/1168/1168924.htm); [KongchangAI](https://kongchang.com/en/articles/z-ai-clarifies-glm-5-5-is-not-delayed-december-launch-plan-unchanged)
- **Status on Dec 7, 2026:** Z.ai's pricing page lists GLM-5.4 as the newest model. The GLM-5.4 API opened Dec 2, 2026. [OFFICIAL, via Penchan] — [Z.ai pricing](https://docs.z.ai/guides/overview/pricing); [Penchan](https://penchan.co/en/ai/glm-5-5/)
- **Status on Dec 15, 2026:** Z.ai's newest Hugging Face repo is GLM-5.3 (Aug 25, 2026), so GLM-5.4 weights do not appear to be public yet. [OFFICIAL HF data] — [huggingface.co/zai-org](https://huggingface.co/zai-org)

**DeepSeek (V5 / V4.2 / V4.1-Pro)**
- **Official changelog, newest entry Dec 14, 2026:** "DeepSeek-V4.1-Flash-1214" update (`deepseek-flash`), improving long-horizon agent tasks, computer use and parallel tool calls. The changelog does not mention V4.1-Pro, V4.2 or V5. The weights repo DeepSeek-V4.1-Flash-1214 was created Dec 12, 2026. [OFFICIAL] — [DeepSeek API changelog](https://api-docs.deepseek.com/updates); [huggingface.co/deepseek-ai](https://huggingface.co/deepseek-ai)
- **Caiwen (Nov 3, 2026), citing industry sources:** V5 is in the planning or selection phase, with release expected in 2027, reportedly trained mainly on Huawei Ascend (950) chips. Neither DeepSeek nor Huawei has confirmed this. An earlier Bank of America forecast of H2 2026 is contradicted. [SINGLE-SOURCE PRESS, relayed by SECONDARY; I did not find the Caiwen URL] — [AI Understanding, Nov 5, 2026](https://aiunderstanding.org/news/deepseek-v5-remains-unreleased-as-reports-point-to-2027-launch); [CellCog](https://cellcog.ai/blog/deepseek-v5-release-date/)
- "deepseek-v5" strings in DeepSeek's open-source Harness code are test placeholders for unknown model names, some with a non-functional 9-token context window. They are not a leak. AI Understanding also says DeepSeek's public roadmap names an unreleased **V4.1-Pro** as the next model in the current family. [SECONDARY] — [AI Understanding](https://aiunderstanding.org/news/deepseek-v5-remains-unreleased-as-reports-point-to-2027-launch)
- **Countdown sites list DeepSeek V5 for Dec 26, 2026.** [RUMOR/SPECULATION; earlier pass] — [LLM Countdowns](https://waifuai.github.io/llm-countdowns/)

**Moonshot (Kimi K3.x / K4)**
- **Latest release:** Kimi K3.1 Pro, released Oct 23, 2026 per Notebookcheck (Oct 24 per Unite.ai). It is "the first model in a new K3.1 series," which implies more K3.1 models, but no names or dates were given. Moonshot says it will raise the cyber capability of its open models "step by step," also without dates. [PRESS/SECONDARY] — [Notebookcheck, Oct 25, 2026](https://www.notebookcheck.net/Kimi-K3-1-Pro-Free-to-try-hacking-skills-deliberately-weakened.1433507.0.html); [Unite.ai](https://www.unite.ai/moonshot-ai-releases-kimi-k3-1-pro-first-model-in-new-k3-1-series/)
- **K3.1 Pro weights appear to have shipped:** the repo moonshotai/Kimi-K3.1-Pro was created Nov 2, 2026, matching the promise of weights "by November 4, 2026." I did not check the license. [OFFICIAL HF data] — [huggingface.co/moonshotai](https://huggingface.co/moonshotai)
- **No "K3.2" was found.** [Absence of evidence]
- **Kimi K4 is a rumor for 2027:** [RUMOR] — [FourWeekMBA](https://fourweekmba.com/ai-kimi-k4-reported-at-5-4t-parameters-1-93x-k3-by-mid-2027/); [Baidu Baike](https://baike.baidu.com/en/item/K4%20Model/3958647); [AIToolsReview](https://aitoolsreview.co.uk/insights/kimi-k4-release-date)
  - MyDrivers (via FourWeekMBA) reported 5.4T parameters and an expected Q2–Q3 2027 release, labeled a leak; Moonshot had not commented.
  - A Baidu Baike entry claims K4 training began Jul 29, 2026 (unverified).
  - As of Nov 23, 2026, Moonshot's blog and Hugging Face organization showed no K4.

**Alibaba Qwen**
- **Qwen4-Max was released Nov 16, 2026, so it is current, not upcoming.** Alibaba Cloud's press release and Model Studio list it at 2.4T total / 71B active parameters, not open-weight. A time-limited Qwen4-Max-Preview ran Nov 11–25 via the Token Plan. [SECONDARY citing OFFICIAL] — [i10x](https://i10x.ai/news/alibaba-releases-qwen4-max-2-4t-flagship-model); [Yotta Labs](https://www.yottalabs.ai/post/qwen-4-release-date-what-is-known-how-to-prepare-2026)
- **Officially previewed:** Alibaba says smaller open-weight Qwen4 models will come "soon," with no date, size or license given (Nov 16, 2026). [SECONDARY citing OFFICIAL] — [i10x](https://i10x.ai/news/alibaba-releases-qwen4-max-2-4t-flagship-model)
- **The first of these appears to be out:** Qwen/Qwen4-35B-A3B and an FP8 version, repos created Dec 3, 2026. This matches a Wikipedia listing for Dec 4, 2026. A December tracker still said Qwen4-27B, Flash and Plus had no dates. [OFFICIAL HF data; SECONDARY] — [huggingface.co/Qwen](https://huggingface.co/Qwen); [Wikipedia: Qwen](https://en.wikipedia.org/wiki/Qwen); [AIToolsReview: Qwen 4](https://aitoolsreview.co.uk/insights/qwen-4)

**Meta (Muse)**
- No successor to Muse Wonder (Oct 12, 2026) has been announced. On Nov 6, 2026 Meta shipped unnamed "specialized" models trained with Wonder to all Muse and Meta AI users; "subscribers still get Wonder itself for harder tasks." [PRESS] — [The New Stack](https://thenewstack.io/meta-muse-specialized-models/); [Meta newsroom, Oct 2026](https://about.fb.com/news/2026/10/introducing-muse-wonder-models/); [Axios, Oct 12, 2026](https://www.axios.com/2026/10/12/meta-new-ai-models-anthropic-openai)
- Reportedly, Zuckerberg's stated goal is "Wonder-level quality in the smaller Spark form factor" for free Muse users. Alexandr Wang said Meta is developing efficient specialized versions. Neither has a date. [SECONDARY, from search snippets of Oct 2026 Muse Wonder coverage; I did not pin down the exact outlet] — [Neowin](https://www.neowin.net/news/meta-joins-the-frontier-ai-model-race-with-muse-wonder-challenging-openai-and-anthropic/); [The New Stack](https://thenewstack.io/meta-muse-specialized-models/)
- As of Oct 24, 2026, Meta had not announced a next-generation open Llama. [SECONDARY] — [FutureAITechX](https://futureaitechx.com/ai/meta-muse-wonder-superintelligence-labs-october-2026)

**Mistral**
- **No next general chat flagship has been announced.** The newest large model is Mistral Large 4 (open weights Oct 29, 2026 per Wikipedia; the HF repo Mistral-Large-4-1T-A52B-NVFP4 was created Oct 15). [SECONDARY + OFFICIAL HF data] — [Wikipedia: Mistral AI](https://en.wikipedia.org/wiki/Mistral_AI); [huggingface.co/mistralai](https://huggingface.co/mistralai)
- **December 2026 announcements are all specialized models:** "Crashtral" (Dec 3, a vehicle-crash physics model, open weights planned for January 2027), Voxtral Transcribe 3 (Dec 2) and Mistral Multimodal Embed (Dec 1–2). None is relevant to CyberPatriot. A Dec 11 review said no new general model had appeared in provider docs. [OFFICIAL news page / SECONDARY] — [Mistral news](https://mistral.ai/news/); [ThinkReview](https://thinkreview.dev/blog/what-happened-to-mistral)

### Inferences
- **For the window through the CyberPatriot National Finals (Mar 12–16, 2027), the plausible new releases are Grok 4.8, GLM-5.5, more Qwen4 open models, more Kimi K3.1-series models, and an unscheduled OpenAI point release.**
  - **Grok 4.8:** in testing, with Musk's "1–2 weeks" already missed.
  - **GLM-5.5:** December target vs. Reuters' possible Q1 2027 slip.
  - **Qwen4 open models:** officially "soon," and the first one has already shipped.
  - **Kimi K3.1 series:** more models implied.
  - **OpenAI:** a point release on its recent ~monthly pace (GPT-6 Oct 7, GPT-6.1 Terra Oct 26, GPT-6.2 Nov 17, GPT-6.3 Astra Dec 11). This is a pattern, not an announcement.
- **Grok 5 before Semifinals (Jan 21–23, 2027) is unlikely.** Musk's own sequence puts 4.8 and 4.9 first, 4.8 has not shipped, and his Grok 5 targets have slipped three times.
- **DeepSeek V5 and Kimi K4 are very unlikely before March 2027,** based on the only reports (Caiwen: 2027; MyDrivers: Q2–Q3 2027). DeepSeek's more likely near-term releases are V4.1-Pro or more V4.1-Flash updates.

### Gaps
- I did not retrieve OpenAI's own GPT-6.2 Cyber announcement (the re:Invent post or X post). The Dec 1 date and "coming soon" quote rely on DataCamp and Apidog.
- No credible press (The Information, The Verge, Bloomberg) report about a named next OpenAI model (GPT-6.4, GPT-7, new Luna) was found. This may reflect search coverage rather than a true absence.
- I found no xAI-official or credible-press confirmation of which users are in the Grok 4.8 test (Grok Bot users? SuperGrok/Premium? Heavy?).
- I did not find the Caiwen DeepSeek V5 article itself.
- I did not check the licenses of Qwen4-35B-A3B or Kimi-K3.1-Pro, or whether the HF repos are gated.
- Out of scope but seen in passing: Gate News (Dec 8, 2026) also claims Anthropic is "finalizing" Claude Sonnet 5.6 and Opus 5.6 with a 2M context, and that Google is working on "Gemini 4 Krypton." These are single-source and unverified; flagged for the Anthropic/Google researchers. — [Gate News](https://www.gate.com/news/detail/grok-48-enters-limited-testing-with-25-trillion-parameters-26147984)

---

## 2. What pre-release or early test results exist (benchmarks, arena codenames, evaluator previews), and how credible are they?

### Takeaway
**Essentially none exist for the truly unreleased models in scope.**
- **Grok 4.8:** no published scores, leaked eval sheets, or Arena or anonymous checkpoints attributed to it; only Musk's qualitative remarks.
- **GPT-6.2 Cyber:** no numbers, only OpenAI's claim that it is better and more token-efficient than GPT-6 Cyber.
- **GLM-5.5, DeepSeek V5, Kimi K4, Grok 5:** no test results of any kind.
- **Arena (formerly LMArena):** no December 2026 anonymous codename attributed to any of these labs was found.
- **OpenRouter:** stealth models (e.g., "Tinsel Alpha," gone Dec 8) have no confirmed lab.

The only hard numbers nearby are for **just-released** models: GPT-6 Cyber, GPT-6.2 Astra/Sol (official system card), Kimi K3.1 Pro and Qwen4-Max. They can serve as baselines for what their successors build on.

### Cited Findings

**Unreleased models: test status**
- **Grok 4.8:**
  - No benchmark scores have been published. The only performance signal is Musk's "evals are starting to climb" (Nov 10, 2026) and "not yet incredible." [CEO CLAIM] — [Minute Mirror](https://minutemirror.com.pk/musk-says-grok-4-8-pre-training-complete-reinforcement-learning-under-way-658864/); [AIToolsRecap, Dec 10, 2026](https://aitoolsrecap.com/Blog/grok-4-8-release-date)
  - Trackers report that no leak, eval sheet or anonymous checkpoint has been attributed to Grok 4.8. Musk reportedly said it is not as good as Claude Opus 5.5 (unverified). [SECONDARY] — [CellCog](https://cellcog.ai/blog/grok-4-8-release-date/); [Sesame Disk](https://sesamedisk.com/grok-4-8-what-we-know/)
  - Gate News (Dec 8) and Big Hat Group (Dec 13) report limited testing but give no results. — [Gate News](https://www.gate.com/news/detail/grok-48-enters-limited-testing-with-25-trillion-parameters-26147984); [Big Hat Group](https://www.bighatgroup.com/blog/xai-weekly-2026-12-07/)
- **GPT-6.2 Cyber:** no benchmark numbers have been published (as of Dec 2, 2026). OpenAI claims "stronger performance on cyber tasks and more efficient token use" than GPT-6 Cyber. [SECONDARY citing OpenAI] — [Apidog](https://apidog.com/blog/how-to-access-gpt-6-2-cyber/); [DataCamp](https://www.datacamp.com/blog/gpt-6-2-cyber-openai)
- **GLM-5.5, DeepSeek V5, Kimi K4, Grok 5:** no evals, leaks or evaluator previews were found. The only figures are parameter counts from management, leaks or the CEO: GLM-5.5 at about 3T (Yicai) or 2–3T (Guolian Minsheng via Kuaikeji); Kimi K4 at 5.4T (MyDrivers); Grok 5 at about 6T (Musk). [PRESS/RUMOR] — [Penchan](https://penchan.co/en/ai/glm-5-5/); [FourWeekMBA](https://fourweekmba.com/ai-kimi-k4-reported-at-5-4t-parameters-1-93x-k3-by-mid-2027/); [MindStudio](https://www.mindstudio.ai/blog/grok-5-release-date-specs)

**Arena and stealth testing**
- LMArena rebranded to "Arena" on Jan 28, 2026. Its anonymous pairwise testing has historically previewed models (e.g., GPT-5 as "summit," Google's "Nano Banana"). Searches on Dec 15, 2026 found **no December 2026 anonymous Arena codename attributed to OpenAI, xAI, Meta, DeepSeek, Moonshot, Qwen, Z.ai or Mistral.** [SECONDARY/encyclopedic] — [Wikipedia: LMArena](https://en.wikipedia.org/wiki/LMArena); [Alignify](https://alignify.co/blog/stealth-model-preview)
- **OpenRouter "cloaked" stealth models:** none has a confirmed lab. [SECONDARY] — [BetterClaw, Dec 2026](https://betterclaw.io/blog/openrouter-free-models); [SingularityByte](https://singularitybyte.com/models/ox-alpha-cloaked-model-openrouter-2026.html)
  - "Tinsel Alpha" (coding and tool use) was listed as "Going away December 8, 2026."
  - Earlier 2026 cloaked models include Ox Alpha (Aug 2026, 1M context), Owl Alpha and Aurora Alpha. As of Oct 6, 2026, OpenRouter had not identified some of them.
  - OpenRouter warns that cloaked models "may log prompts and use them for training."

**Baselines: just-released models (not upcoming, but the predecessors of upcoming ones)**
- **GPT-6 Cyber** (announced Nov 5, 2026; Daybreak Red only): ExploitGym 48.5% vs 32.1% for GPT-5.6 Cyber. Reportedly the first OpenAI model rated "Critical" for cybersecurity under its Preparedness Framework. Real-world claims: 948 working Linux kernel exploits and 81 new high-severity Firefox bugs. [SECONDARY citing OpenAI/AWS; single secondary for the real-world counts] — [DataCamp](https://www.datacamp.com/blog/gpt-6-2-cyber-openai); [Apidog](https://apidog.com/blog/how-to-access-gpt-6-2-cyber/)
- **GPT-6.2 Astra / Sol, official system card** (published Nov 17, 2026; updated Nov 22), Preparedness cyber evals (Astra / Sol): [OFFICIAL] — [OpenAI Deployment Safety Hub, GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/cybersecurity-trusted-access-for-cyber)
  - SEC-Bench Pro (vulnerability reproduction, pass@1): 86.75% / 88.34%
  - ExploitBench V8: 100% / 100%
  - ExploitBench Internal Port: 53.5% / 50.5%
  - Sandbox Bench: 36.4% / 25.0%
  - UK AISI vulnerability discovery (Astra only): 88.6%
  - Irregular CyScenarioBench (Astra only): 63%
  - Irregular FrontierCyber (Astra only): 68/217
- **Kimi K3.1 Pro** (Oct 23, 2026): Moonshot's own figures are unverified per Notebookcheck, except the AA index, which came via Simon Willison. [PRESS relaying VENDOR CLAIMS] — [Notebookcheck](https://www.notebookcheck.net/Kimi-K3-1-Pro-Free-to-try-hacking-skills-deliberately-weakened.1433507.0.html)
  - Terminal-Bench 4.0: K3.1 Pro 65.7% vs Claude Opus 5.5 66.4% vs GPT-6 Astra 58.2%
  - Artificial Analysis Intelligence Index: K3.1 Pro 55 vs Opus 5.5 58
  - xdev-bench-hard (in-house exploitation of recently disclosed vulnerabilities): final model 81%, a checkpoint without cyber mitigations 90.5%, original K3 33.3% (K3 figure via The Next Web)
- **Qwen4-Max** (Nov 16, 2026): 6th on the Code Arena leaderboard. Alibaba claims "strong scores" on Agents' Last Exam, the Vals Index, JobBench and Chartography but gives no numbers. Its in-house Work360 benchmark shows it beating Qwen3.8-Max. [SECONDARY citing OFFICIAL] — [i10x](https://i10x.ai/news/alibaba-releases-qwen4-max-2-4t-flagship-model)

### Inferences
- **Any "test results" for Grok 4.8, GPT-6.2 Cyber, GLM-5.5 or DeepSeek V5 circulating on Dec 15, 2026 should be treated as unverified.** I found no credible source for any.
- The user's belief that test results exist is best supported for:
  1. **OpenAI's cyber line:** GPT-6 Cyber numbers, plus GPT-6.2 Astra/Sol system-card cyber evals, which GPT-6.2 Cyber presumably builds on. That is an inference from the naming, not stated.
  2. **Just-released open-weight models**, such as Kimi K3.1 Pro's Terminal-Bench 4.0 score.
- None of these are pre-release tests of an unreleased model that $20 or free users will get.

### Gaps
- I did not fetch the live Arena leaderboard or its "new/anonymous model" announcements; X/Twitter posts from the Arena account were not searchable in depth.
- I found no evaluator preview (UK AISI, US CAISI, METR, Irregular, Apollo) for any unreleased model in scope.
- I did not check artificialanalysis.ai, vals.ai or tbench.ai for pre-release entries (e.g., "Grok 4.8 (beta)").

---

## 3. What is known about availability on ChatGPT Plus / Free, SuperGrok / Grok free, and free chat / open weights?

### Takeaway
**Nothing official says how any unreleased model in scope will reach $20 or free users.**
- **GPT-6.2 Cyber is effectively unavailable to CyberPatriot students:** cyber models are for approved organizations only (Daybreak Red), not Plus or Free.
- **Grok 4.8:** xAI has announced no tiers, and its consumer plan near $20 costs $30 (no $20 xAI plan).
- **Open-weight labs:** the realistic free upgrades in the next three months are DeepSeek's V4.1-Flash updates (free chat, open weights; Dec 14 is official), Kimi K3.1 Pro (free "limited usage" on the web, weights posted), Qwen4 small open models (Qwen4-35B-A3B on HF Dec 3) and possibly GLM-5.5 (date contested; licensing unannounced).
- **OpenAI Free** is currently GPT-6 Luna, with no announced Free upgrade.

### Cited Findings

**OpenAI**
- **Cyber models are org-only.** Daybreak Red, for approved business or enterprise orgs with SSO/MFA and admin-enabled projects, holds the cyber models (GPT-6 Cyber now, GPT-6.2 Cyber "will join"). Daybreak Blue is the only option for individuals; it includes reduced-refusal GPT-6 Sol and Luna and **no cyber-specialized models.** Neither page says ChatGPT Free or Plus includes GPT-6.2 Cyber. [SECONDARY citing OpenAI docs] — [Apidog, Dec 2, 2026](https://apidog.com/blog/how-to-access-gpt-6-2-cyber/); [DataCamp](https://www.datacamp.com/blog/gpt-6-2-cyber-openai)
- The official GPT-6.2 system card describes Trusted Access for Cyber (Daybreak) as a route for "qualified organizations and practitioners" doing authorized defensive work. Daybreak Red requires separate approval and stronger verification and can unlock "more permissive configurations and cyber-specialized models." [OFFICIAL, from the search-result summary of the system card page; my fetch did not reach that section's body] — [OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/cybersecurity-trusted-access-for-cyber)
- The Daybreak Credit Program (up to $25M in AWS credits, $50K per selected org, credits expiring Mar 31, 2027) targets critical-infrastructure sectors, not students. [SECONDARY] — [DataCamp](https://www.datacamp.com/blog/gpt-6-2-cyber-openai)
- **Recent precedent for Plus:** GPT-6.3 Astra (Dec 11, 2026) rolled out to Plus, Pro, Business, Edu and Enterprise; CNBC does not mention Free. Plus/Pro/Business get "three times more usage than with GPT-6.2 Astra." [PRESS] — [CNBC](https://www.cnbc.com/amp/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html)
- **Free tier:** the Oct 29, 2026 "GPT-6 in ChatGPT" update "applies to Free and Go users, and people using ChatGPT without signing in." No newer Free-tier model change is listed through Dec 11. [OFFICIAL] — [OpenAI Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes)
- **GPT-5.6 Sol leaves Chat around Dec 23, 2026** (target). It stays available through Daybreak Blue. [OFFICIAL] — [OpenAI Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes)
- **gpt-oss:** no successor exists, so the free local/hosted OpenAI option remains gpt-oss-120b/20b (Aug 2025). [OFFICIAL HF data] — [huggingface.co/openai](https://huggingface.co/openai)

**xAI**
- **Grok 4.8:** no tiers, pricing, API ID or context window have been announced (as of Dec 10–13, 2026). Musk's described rollout order is a "soft rollout" to Grok Bot users first. [SECONDARY/PRESS] — [Minute Mirror](https://minutemirror.com.pk/musk-says-grok-4-8-pre-training-complete-reinforcement-learning-under-way-658864/); [Big Hat Group](https://www.bighatgroup.com/blog/xai-weekly-2026-12-07/); [AIToolsRecap](https://aitoolsrecap.com/Blog/grok-4-8-release-date)
- **Current xAI consumer tiers** (as reported): Free, Plus $8, Premium $30, Super $100, Ultra $200 per month. Wikipedia instead describes "SuperGrok" at $30/month (with Grok Build) and SuperGrok Heavy, so names conflict across sources. No xAI plan costs $20; the nearest is $30. [SECONDARY, conflicting names] — [AIToolsRecap](https://aitoolsrecap.com/Blog/grok-4-8-release-date); [Wikipedia: Grok](https://en.wikipedia.org/wiki/Grok_(chatbot))
- **Grok 5:** no pricing or tiers have been announced; $30/$300 "Grok 5 tiers" on some sites are speculation (earlier pass). [SECONDARY] — [Geotoolbox](https://geotoolbox.ai/blog/grok-5)
- **Free Grok history:** xAI has a record of temporary free access at launches. Grok 4 was free "without limits for a limited time" starting Aug 10, 2025, after which free users got two prompts per two hours. [SECONDARY/encyclopedic] — [Wikipedia: Grok](https://en.wikipedia.org/wiki/Grok_(chatbot))

**DeepSeek**
- **Open weights:** V4.1-Flash-1214 is on Hugging Face (repo Dec 12, 2026) and in the API (Dec 14, 2026). [OFFICIAL] — [DeepSeek changelog](https://api-docs.deepseek.com/updates); [huggingface.co/deepseek-ai](https://huggingface.co/deepseek-ai)
- **Free chat:** DeepSeek's web chat was reported free with no paid tier (earlier pass; TechRadar). No V5 access details exist. [SECONDARY] — [TechRadar](https://techradar.com/pro/deepseek-ai-review)

**Moonshot**
- **Free chat:** K3.1 Pro is on the free plan with "Limited usage" on the web and in Kimi Work; the amount is not stated. K3.1 Pro Highspeed requires the Pro plan or higher. [PRESS] — [Notebookcheck](https://www.notebookcheck.net/Kimi-K3-1-Pro-Free-to-try-hacking-skills-deliberately-weakened.1433507.0.html)
- **Open weights:** the repo moonshotai/Kimi-K3.1-Pro exists (created Nov 2, 2026). The model has 2.8T total / 104B active parameters, far beyond home hardware. [OFFICIAL HF data; PRESS] — [huggingface.co/moonshotai](https://huggingface.co/moonshotai); [Notebookcheck](https://www.notebookcheck.net/Kimi-K3-1-Pro-Free-to-try-hacking-skills-deliberately-weakened.1433507.0.html)

**Qwen**
- **Qwen4-Max:** not open-weight. It is offered via QwenCloud (Token Plan, API), QwenWork and QwenStudio. Free access on Qwen Chat is **not confirmed**. [SECONDARY citing OFFICIAL] — [i10x](https://i10x.ai/news/alibaba-releases-qwen4-max-2-4t-flagship-model)
- **Open weights:** Qwen4-35B-A3B (plus FP8) is on Hugging Face (Dec 3, 2026); more small open Qwen4 models are promised "soon." [OFFICIAL HF data; SECONDARY citing OFFICIAL] — [huggingface.co/Qwen](https://huggingface.co/Qwen); [i10x](https://i10x.ai/news/alibaba-releases-qwen4-max-2-4t-flagship-model)

**Z.ai (GLM)**
- GLM-5.4 launched on Z.ai's Coding Plan on Nov 23 and in the API on Dec 2, 2026. No GLM-5.4 weights are on Hugging Face (newest GLM-5.3, Aug 25). Nothing is known about GLM-5.5 access or licensing. Earlier GLM generations had a free Z.ai chat and MIT-licensed weights (earlier pass, secondary). [OFFICIAL via Penchan; OFFICIAL HF data] — [Penchan](https://penchan.co/en/ai/glm-5-5/); [huggingface.co/zai-org](https://huggingface.co/zai-org)

**Meta**
- Muse Wonder is reserved for subscribers; unnamed Wonder-trained models are free for all Muse and Meta AI users (Nov 6, 2026). No future-model tiering has been announced. [PRESS] — [The New Stack](https://thenewstack.io/meta-muse-specialized-models/)

**Mistral**
- Vibe Free gives "limited access to Vibe, including our latest models" (earlier pass). Mistral Large 4 weights are open. No upcoming chat model has been announced. [OFFICIAL] — [Mistral pricing](https://mistral.ai/en/pricing); [huggingface.co/mistralai](https://huggingface.co/mistralai)

**Summary table (Dec 15, 2026)**

| Model | Status | ~$20 tier | Free tier (CP-19 training-legal) | Open weights | Timing signal |
|---|---|---|---|---|---|
| GPT-6.2 Cyber | Announced Dec 1, unreleased | No (Daybreak Red orgs only) | No | No | "Coming soon" (no date) |
| Next OpenAI point release (unnamed) | Not announced | Plus got the last 3 launches (pattern) | Unknown; Free = GPT-6 Luna | No | ~monthly cadence (inference) |
| gpt-oss successor | None announced | n/a | n/a | n/a | None |
| Grok 4.8 | Limited testing (reported) | No xAI $20 plan; tiers unannounced | Unknown | Not announced | Musk's "1–2 weeks" (Nov 17) missed |
| Grok 5 | Musk statements only | Unannounced ($30+ plans exist) | Unknown | No | Musk, Nov 10: "2 or 3 months" |
| GLM-5.5 | Press-reported, Z.ai "ready soon" | Unknown | Unknown | Unknown | Dec 2026 (Yicai) vs Q1 2027+ (Reuters) |
| DeepSeek V5 | Rumor | n/a | Likely free chat (inference from history) | Unknown | 2027 (Caiwen, single-source) |
| DeepSeek V4.1-Flash-1214 | **Released Dec 14** | n/a | Free chat (reported) | Yes (HF Dec 12) | Shipped |
| Kimi K3.1 series (next models) | Implied, no names | n/a | K3.1 Pro: free "limited usage" | K3.1 Pro: yes | None |
| Kimi K4 | Rumor | n/a | n/a | n/a | Q2–Q3 2027 (leak) |
| Qwen4 small open models | Promised "soon"; 35B-A3B out | n/a | Via local/hosted | Yes (35B-A3B, Dec 3) | "Soon" |
| Next Muse model | None announced | Muse subscription (price conflicting) | Wonder-trained models free | No | None |
| Next Mistral chat flagship | None announced | Pro $14.99 | Vibe Free | Large 4: yes | None |

### Inferences
- **For a ChatGPT Plus user, the next OpenAI flagship will probably arrive on Plus at launch,** based on the GPT-6, GPT-6.1 Terra and GPT-6.3 Astra precedent. **For a free user, the realistic near-term gains come from open-weight labs, not OpenAI or xAI.**
- **The Grok Build free tier is the most plausible free path to a new Grok model.** Earlier notes found it defaults to Grok 4.7. This is an inference; xAI has said nothing about Grok 4.8 there.
- **Qwen4-35B-A3B may be the most relevant new local model for students.** With 35B total / about 3B active parameters, it would likely fit a 24 GB GPU at 4-bit quantization. That estimate is mine, not a sourced hardware figure.

### Gaps
- No official statement on $20 or free access for Grok 4.8, Grok 5, GLM-5.5 or any next OpenAI model.
- Sources conflict on whether individuals can get any cyber-specialized OpenAI model. One search snippet mentioned identity verification at "chatgpt.com/cyber," but Apidog says individuals can join only Daybreak Blue, which has no cyber models. I could not resolve this.
- I could not reach Qwen Chat's free model roster or Z.ai's free chat roster.

---

## 4. Are there test results relevant to cybersecurity, sysadmin/terminal tasks or networking for these models?

### Takeaway
**No upcoming model in scope has any published cyber, terminal or networking result.** The nearest data points:
- **OpenAI's cyber line:** GPT-6 Cyber's ExploitGym 48.5%, plus official GPT-6.2 Astra/Sol cyber evals. These models are restricted or paid, and the cyber variants are offensive-capable models for vetted orgs, not tools for students.
- **Kimi K3.1 Pro:** Terminal-Bench 4.0 65.7% (vendor figure), roughly at Opus 5.5's 66.4%, and free to try.
- **Deliberate filtering by Chinese labs:** Moonshot and Alibaba say they removed offensive cyber data from training, which may make their next open models weaker on offensive tasks by design.

I found **no Cisco/networking benchmark for any upcoming model.**

### Cited Findings
- **GPT-6.2 Cyber:** no results published; claimed "stronger performance on cyber tasks" than GPT-6 Cyber (Dec 1, 2026). [SECONDARY citing OpenAI] — [Apidog](https://apidog.com/blog/how-to-access-gpt-6-2-cyber/)
- **GPT-6 Cyber** (Nov 5, 2026): ExploitGym 48.5% (vs 32.1% for GPT-5.6 Cyber); honeypot scope tests 99.93% without its safety prompt and 100% with it. [SECONDARY citing OpenAI/AWS] — [DataCamp](https://www.datacamp.com/blog/gpt-6-2-cyber-openai)
- **GPT-6.2 Astra/Sol** (system card, Nov 17, 2026): SEC-Bench Pro 86.75% / 88.34%; Sandbox Bench 36.4% / 25.0%; UK AISI vulnerability discovery (Astra) 88.6%; Irregular FrontierCyber (Astra) 68/217. Full list in §2. [OFFICIAL] — [OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/cybersecurity-trusted-access-for-cyber)
- **Kimi K3.1 Pro** (Oct 23, 2026): [PRESS relaying VENDOR CLAIMS] — [Notebookcheck](https://www.notebookcheck.net/Kimi-K3-1-Pro-Free-to-try-hacking-skills-deliberately-weakened.1433507.0.html)
  - Terminal-Bench 4.0: 65.7% (Opus 5.5 66.4%, GPT-6 Astra 58.2%), Moonshot's figures
  - xdev-bench-hard exploitation: 81% (90.5% before mitigation)
  - Moonshot "identified and removed cyber-related data from both training stages" for the open-weight release and aims "not to release open weights that would extend the absolute frontier of cyber capability."
- **Qwen4-Max** (Nov 16, 2026): Alibaba says offensive cyber material was filtered from training data, with no third-party safety evaluation cited. No terminal or cyber benchmark figures were given. [SECONDARY citing OFFICIAL] — [i10x](https://i10x.ai/news/alibaba-releases-qwen4-max-2-4t-flagship-model)
- **DeepSeek V4.1-Flash-1214** (Dec 14, 2026): officially "enhanced" long-horizon agent tasks, computer use and parallel tool calls. These capabilities matter for terminal and sysadmin agents, but no numbers were published. [OFFICIAL] — [DeepSeek changelog](https://api-docs.deepseek.com/updates)
- **Grok 4.8 / Grok 5 / GLM-5.5 / DeepSeek V5:** no cyber, terminal or networking results found. Grok Build reportedly gained post-quantum crypto-audit workflows and persistent SSH agents (Dec 2026, secondary roundup), but these are product features, not model evals. [SECONDARY] — [Big Hat Group](https://www.bighatgroup.com/blog/xai-weekly-2026-12-07/)

### Inferences
- **CyberPatriot is defensive work** (hardening, forensics questions, Cisco configuration). The offensive-exploit evals above (ExploitGym, xdev-bench, SEC-Bench) are only loose proxies for that.
- **Terminal-Bench-style agentic scores are the most transferable signal for scripting and hardening,** and Kimi K3.1 Pro's is the only recent free-model figure found. It is vendor-reported.
- **Cyber-data filtering by Moonshot and Alibaba targets offensive capability.** Its effect on defensive hardening advice is unknown, though plausibly small. I found no evidence either way.
- **The OpenAI Cyber line is irrelevant to students in practice.** It is org-gated, and CP-19 rules allow only unpaid tools for training anyway.

### Gaps
- No networking (Cisco IOS / Packet Tracer) evaluation exists for any upcoming model in scope.
- No independent (non-vendor) Terminal-Bench, CyberGym or Cybench run was found for Kimi K3.1 Pro, Qwen4-Max or DeepSeek V4.1-Flash-1214.
- No pre-release cyber evaluations by UK AISI, US CAISI or third-party red teams were found for Grok 4.8, GLM-5.5 or GPT-6.2 Cyber.
