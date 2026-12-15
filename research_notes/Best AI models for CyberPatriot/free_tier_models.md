# Free (unpaid) AI tiers as of December 15, 2026: which models, what limits, which is best for CyberPatriot study

Scope note: CP-19 §3010.4 allows only "UNPAID AI tools" for training. Anything that costs money is marked **OUT OF BOUNDS**, including $4.99 Google AI Plus, $8 ChatGPT Go, $8 Grok Plus, buying OpenRouter credits, and Groq's paid Developer plan. Source labels: [OFFICIAL] = vendor page or help center; [PRESS] = established tech press; [SECONDARY] = blogs, SEO comparison sites, and aggregators. Unless stated otherwise, every page was fetched or searched on Dec 15, 2026.

---

## 1. ChatGPT Free (and Go): which models, limits, reasoning, uploads, code, search?

### Takeaway
ChatGPT Free runs **GPT-6 Luna**, the smallest GPT-6 model, with **unlimited everyday text chats** (abuse safeguards apply), a "Think" reasoning button, web search, and capped uploads, data analysis, image generation, deep research and Codex. GPT-6 Sol, GPT-6.2 Sol and GPT-6.3 Astra are not available on Free. OpenAI's own pages disagree on whether the Free model is GPT-6 Luna or GPT-5.6 Luna. **ChatGPT Go costs $8/month, so it is paid and out of bounds.**

### Cited Findings
- **Pricing page, Free column (fetched Dec 15, 2026):** lists "GPT-6 Luna", "GPT-6.1 Terra", and "GPT-5 Thinking Mini" as included. It also lists "Unlimited text chats with GPT-6, subject to abuse guardrails". Uploads are "limited messages with uploads"; data analysis, deep research, image generation and voice are each "Limited". Codex is "limited access on desktop". Web search is included. The GPT Instant context window is listed as 27K (about 12 pages of input). Image generation with Thinking and voice with video are not included. [OFFICIAL] — [ChatGPT pricing](https://chatgpt.com/pricing)
- **Release notes, Oct 7, 2026:** GPT-6 with Intelligent UI launched for paid plans and reached Free and Go the next day. "Free and Go use GPT-6 Luna"; Plus, Pro, Business and Enterprise use GPT-6 Sol. [OFFICIAL] — [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- **Newer models are paid-only in the release notes:** GPT-6.1 Terra in Work/Codex (Oct 26, 2026) lists Plus/Pro/Business/Enterprise/Edu, and GPT-6.2 in Chat (Nov 23, 2026) lists Plus/Pro/Business/Enterprise. Free is not listed for either. A Dec 14, 2026 note says "Instant text chats remain unlimited" but does not name a plan. [OFFICIAL] — [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- **Conflict, Free Tier FAQ (page shows "Updated: 2 hours ago" on Dec 15, 2026):** says Free users get **"GPT-5.6 Luna"**, not GPT-6 Luna. Reasoning: on desktop, select "Think" in the message box; on mobile, use "+ → Think harder". Everyday text messages are unlimited, with abuse safeguards. Data analysis, file and image uploads, and image creation **each have separate limits**, and hitting one does not affect the others. Library storage is 512 MB. Web search is included. Ads "may appear on the Free tier in certain countries". New GPT creation is not available on Free. The FAQ does **not** describe a downgrade to a weaker model; when you hit a limit, ChatGPT shows when you can try again. [OFFICIAL] — [ChatGPT Free Tier FAQ](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq)
- **Secondary sources note the same conflict.** One says OpenAI's pricing page and Oct 7 release note name GPT-6 Luna, while its Free Tier FAQ and models article still name GPT-5.6 Luna. It also says Free "doesn't get Sol at any volume". [SECONDARY] — [geotoolbox (Dec 2026)](https://geotoolbox.ai/blog/chatgpt-pricing); [Grizzly Peak Software](https://www.grizzlypeaksoftware.com/articles/p/what-model-does-chatgpts-free-tier-use-in-2027-and-how-it-compares-x86ujp3u)
- **Engadget, Aug 12, 2026 (pre-GPT-6, partly superseded):** Free was limited to GPT-5.6 Luna. Unlimited text chats began the week of Aug 10, 2026. There is one reasoning mode via the Think button, with no effort slider. Image generation, uploads, Deep Research, voice, Codex and Work have separate caps, plus one weekly limit visible under Settings > Usage. Free users see ads in a "sponsored" section below answers, except on sensitive topics. **Go costs $8/month and also shows ads**; Plus has no ads. Free accounts are opted into model training by default, and you can opt out under Data Controls. [PRESS] — [Engadget](https://engadget.com/2234173/chatgpt-free-features-2026)
- **Go price corroborated at $8:** "Free, Go $8, Plus $20, Pro from $100" (Dec 2026). The official pricing page did not render the Go price in my fetch. [SECONDARY] — [The AI Career Lab](https://theaicareerlab.com/blog/chatgpt-pricing-plans-explained); [ChatGPT pricing](https://chatgpt.com/pricing)
- **History (superseded):** GPT-5.5 Instant reached free users May 5, 2026, replacing GPT-5.3 Instant. The GPT-5.6 Luna era ran from Aug 6, 2026, and GPT-6 Luna from Oct 8, 2026. [SECONDARY] — [Wikipedia: GPT-5.5](https://en.wikipedia.org/wiki/GPT-5.5); [ChatGPT Pricing Dec 2026 (geotoolbox)](https://geotoolbox.ai/blog/chatgpt-pricing)

### Inferences
- ChatGPT Free is the most generous free tier for **volume**: unlimited text chat, plus web search and a Think mode. The model is OpenAI's lightest current tier, so its depth on complex PowerShell/Bash or multi-step Cisco configurations is probably below Claude Sonnet 5.5. That comparison is inferred from tier naming; no benchmark directly compares Luna and Sonnet 5.5.
- "GPT-6.1 Terra" in the pricing page's Free column most likely means limited Codex/Work access, not chat. The release notes never list Free for GPT-6.1 Terra. This is unconfirmed.
- Ads do not make Free a "paid version". Go costs $8 and is clearly paid.

### Gaps
- OpenAI does not publish numeric caps for uploads, data analysis, deep research or Codex on Free.
- I could not resolve the GPT-6 Luna vs GPT-5.6 Luna conflict. The pricing page and release notes (GPT-6 Luna) are newer and more specific than the FAQ, which looks stale on this point.
- Whether Free's "Think" button uses GPT-5 Thinking Mini or a GPT-6 Luna reasoning mode is not stated.

---

## 2. Claude Free: which model, limits, features?

### Takeaway
Claude Free gives **Claude Sonnet 5.5** (the free default since late Sep 2026) and Haiku, but **not Opus 5.5 or Fable**. Usage limits reset every 5 hours and weekly, with no published numbers. Features include web search, code execution and file creation, Artifacts, Projects (up to 5), memory, connectors and voice. Claude Code and Research are excluded. One CyberPatriot-relevant catch: Anthropic says "higher-risk cybersecurity tasks will visibly fall back to Sonnet 5."

### Cited Findings
- **Pricing page, Free ($0, "Free for everyone", fetched Dec 15, 2026):** Sonnet: Yes; Haiku: Yes; Opus: No; Fable: No. Usage is "Limited" every 5 hours and every week, with no numbers. Web search, "Create and edit files with code execution", Artifacts, Projects (up to 5), Memory, Connectors, Voice mode, Claude Design/Slides/Docs, Skills, Desktop extensions and Incognito chats are included. Claude Code, Research, and Claude Sheets/Whiteboards are not. The page offers no free individual student plan; Claude for Education is an institutional plan. [OFFICIAL] — [Claude pricing](https://claude.com/pricing)
- **Sonnet 5.5 is the free model (Sep 28, 2026):** "it's now the model used for the free tier on claude.ai". It is "priced the same as Sonnet 5 but appears to beat it on every benchmark" and "appears to be almost as good as Opus 5.5 on some coding tasks". [SECONDARY, reputable independent developer] — [Simon Willison, Sep 28, 2026](https://simonwillison.net/2026/Sep/28/claude-sonnet-5-5/)
- **Notebookcheck, Sep 30, 2026, quoting Anthropic:** "anyone can chat with Claude using Sonnet 5.5 on Claude.ai, available on web, iOS, and Android." Opus 5.5, released a week earlier, is paid-only. "In Claude Code and our apps, the default effort is set to Medium"; paid users can raise effort in the model picker. **"higher-risk cybersecurity tasks will visibly fall back to Sonnet 5"**, while finding and fixing bugs in your own code works as before. Haiku 5.5 was "due in the coming weeks" as of that date. [PRESS] — [Notebookcheck](https://www.notebookcheck.net/Claude-Sonnet-5-5-is-available-on-the-free-plan-unlike-Opus-5-5.1411941.0.html)
- **Before that:** Sonnet 5 (launched June 30, 2026) was the default for Free and Pro. [PRESS/SECONDARY] — [TechCrunch, Jun 30, 2026](https://techcrunch.com/2026/06/30/anthropic-launches-claude-sonnet-5-as-a-cheaper-way-to-run-agents); [EdTech Innovation Hub](https://www.edtechinnovationhub.com/news/anthropic-makes-claude-sonnet-5-the-default-for-free-and-pro-users)
- **Message-count estimates are unofficial and conflict:** about 10–30 messages/day, about 15–40 per 5 hours, or about 20–30/day. Anthropic says the count "varies with demand". [SECONDARY, unverified] — [prophetchrome](https://prophetchrome.com/blog/is-claude-ai-free); [toolcolumn](https://www.toolcolumn.com/learn/claude-usage-limits-by-plan); [bakedwith](https://www.bakedwith.com/en/blog/using-claude-for-free-features-limits-alternatives)
- **Secondary roundups** call Claude's free tier "the tightest limits among the big three". [SECONDARY] — [aibusinessweekly](https://aibusinessweekly.net/p/best-free-ai-chatbot); [admix](https://admix.software/blog/best-free-ai-chatbots)

### Inferences
- **Sonnet 5.5 is probably the strongest model on any mainstream consumer free tier as of Dec 2026.** It is a current-generation mid-tier model that Willison found "almost as good as Opus 5.5 on some coding tasks". By comparison, ChatGPT Free uses the smallest GPT-6 tier and the Gemini app free tier mostly uses 3.5 Flash-Lite. This ranking is inferred, not benchmarked.
- The 5-hour and weekly limits make Claude Free better for a few high-value sessions (debugging a hardening script, explaining an OSPF or ACL configuration) than for all-day drilling.
- The cyber fallback probably affects offensive or exploit-style prompts more than defensive hardening and configuration questions. Students may sometimes get Sonnet 5 answers on security topics. This is untested.
- Free users apparently cannot raise effort above Medium. This is inferred from "paid users can raise the effort level".

### Gaps
- No official numeric Free limits.
- Whether Haiku 5.5 has shipped, and whether it is the Haiku on Free, is not confirmed by an official Anthropic page in my sources.
- Whether Free gets extended thinking toggles beyond Medium default effort is not stated on the pricing page.

---

## 3. Google: Gemini app free tier, AI Studio free tier, Gemini CLI, student offer

### Takeaway
Since **Oct 9, 2026, the free Gemini app has been heavily downgraded.** Free users get only "Auto" with Gemini 3 models, mostly **Gemini 3.5 Flash-Lite**. Gemini 4 models (Hydrogen in $4.99 AI Plus; Neon, Argon and Carbon in Pro/Ultra) are not available for free app chat. **Google AI Studio's free tier is much stronger:** Gemini 4 Hydrogen, 3.8 Flash and 3.6 Flash are "Free of charge" there, but free-tier content is used to improve Google products. Gemini CLI was **replaced by Antigravity CLI for unpaid users on June 18, 2026.** The free-year AI Pro student offer is for **college** students, needs a payment method, and auto-renews at $19.99. Under CP-19 that is an ambiguous "paid version" (see section 6).

### Cited Findings
**Gemini app (consumer)**
- **9to5Google, Oct 9, 2026:** free users "without a plan" can no longer choose models; the only picker option is "Auto" with "Gemini 3 models". Google's support doc called this model (3.5) Flash-Lite. Google says: "Gemini will use auto model selection to send each prompt to the Gemini model that suits it best". Most prompts go to Flash-Lite, and some may go to Flash or Pro. With smart selection off, free chats use Flash-Lite for everything. AI Plus will be limited to Flash-Lite and (3.8) Flash. New Low/Medium/High effort levels replaced "Extended"; the article is inconsistent on whether free users get them. [PRESS] — [9to5Google](https://9to5google.com/2026/10/09/gemini-auto-free-users/)
- **Corroborating reports:** "Google Limits Free Gemini to Flash-Lite: What Changes Starting Oct. 9". Free users lose Gemini 3.6 Flash and 3.1 Pro, and 3.5 Flash-Lite becomes the only model. [PRESS] — [TechRepublic](https://www.techrepublic.com/article/news-google-gemini-free-flash-lite-access/) (headline only; the page returned 403); [Tom's Guide](https://www.tomsguide.com/ai/google-is-taking-away-free-access-to-these-gemini-models-try-these-7-free-alternatives-instead) (headline and search summary; body not retrievable)
- **Official subscriptions page (fetched Dec 15, 2026):** Free ($0) offers "Access to Gemini", 15 GB storage, and limited Tasks, file upload size, usage limits, image generation and Antigravity agent requests. My reading of the flattened table is approximate. It names **no** model for Free. **Google AI Plus is $4.99/mo and includes "Gemini 4 Hydrogen"** and limited Gemini Omni Flash, so it is **OUT OF BOUNDS**. Gemini 4 Neon and Carbon are on higher paid tiers. [OFFICIAL] — [Google AI plans](https://gemini.google/subscriptions/)
- **Official release notes:** Gemini 4 Argon reached AI Pro and Ultra only (Oct 13, 2026). **Tasks in Gemini** became free for "hundreds of millions of users" in the US, India, Canada, Australia, Japan and Korea, running on the "Hydrogen 4 model" (Nov 17, 2026). A **new Gemini agent** began "Rolling out free of charge in English in the U.S., Canada, and Australia" for users 18+ (Dec 14, 2026). Next-generation Gemini Live is free on Android and iOS for users 18+, outside the EEA, UK, Switzerland and Nigeria (Dec 14, 2026). [OFFICIAL] — [Gemini Apps release notes](https://gemini.google/release-notes/)
- **Limits:** no published prompt count. One source describes a compute budget refilling every 5 hours up to a weekly cap, a 32K-token context window on Free, and free users throttled first at peak times. [SECONDARY, unverified] — [ai-toolbox (2026)](https://www.ai-toolbox.co/gemini-management-and-productivity/gemini-usage-limits-2026)

**Google AI Studio / Gemini API free tier**
- **Pricing page (fetched Dec 15, 2026), "Free of charge" in the free tier:** **Gemini 4 Hydrogen**, Gemini 4 Live, Gemini 3.8 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.1 Flash-Lite, Gemini 3 Flash Preview, Gemini 2.5 Flash-Lite, plus Live, TTS and transcription models. **Not available on the free tier:** Gemini 4 Carbon, Gemini 4 Neon, Gemini 4 Argon, Gemini 3.1 Pro Preview. For every free model, "content used to improve our products" is **Yes**. The free tier card includes "Google AI Studio access" ("Get started for Free"). Gemma 4's row was truncated in my fetch. [OFFICIAL] — [Google AI Studio pricing](https://aistudio.google.com/docs/pricing)
- **Rate limits:** applied per project, not per key; they vary by model, and daily quotas reset at midnight Pacific. The docs say default limits are 0.3x standard. I found no published Hydrogen free-tier RPM/RPD. Community estimates for 3.x Flash (about 10 RPM / 1,500 RPD) are not confirmed by Google. [OFFICIAL] — [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits); [SECONDARY] — [klymentiev](https://klymentiev.com/blog/gemini-api-free-tier)

**Gemini CLI**
- **Official quota page banner:** "Gemini CLI was replaced by Antigravity CLI on June 18th, 2026" for unpaid and Google One users. The page still lists legacy limits: personal Google account 1,000 requests/user/day across the Gemini family, and unpaid API key 250 requests/day, **Flash only**. [OFFICIAL] — [Gemini CLI quotas](https://geminicli.com/docs/resources/quota-and-pricing); [SECONDARY] — [dev.to](https://dev.to/owen_fox/gemini-cli-free-tier-shut-down-6-fixes-that-work-2026-26hc)

**Student offer**
- **Google blog, Aug 19, 2026:** "Eligible college students in the U.S." get "one year free of Google AI Pro" (Gemini Spark, higher limits, 5 TB). Eligible college students outside the U.S. get Google AI Plus free. Sign-up is at one.google.com/ai-student. [OFFICIAL] — [Google blog](https://blog.google/products-and-platforms/products/education/back-to-school-2026/)
- **Secondary and support summaries:** redeem by **Dec 31, 2026**; a payment method is required; the plan **auto-converts to $19.99/mo** after 12 months unless cancelled. [SECONDARY/OFFICIAL via search summary] — [Google support: AI Pro student trial](https://support.google.com/gemini/answer/16417758); [MacRumors, Aug 19, 2026](https://macrumors.com/2026/08/19/students-free-year-google-ai-pro)

### Inferences
- For a CyberPatriot student on a personal Google account, **AI Studio, not the Gemini app, is the strongest free Google option.** It offers Gemini 4 Hydrogen and 3.8 Flash at no cost, with a playground UI and system prompts. The trade-off is that prompts may be used for training, and AI Studio is a developer tool.
- The free Gemini app (3.5 Flash-Lite for most prompts) is now probably the weakest of the big three free chat tiers for technical depth.
- Most CyberPatriot competitors are middle or high school students, so the **college-only** AI Pro offer likely does not apply to them. Even when it does, the product is "Google AI Pro", a $19.99/month paid SKU provided at zero cost, which is the definition question CP-19 leaves open.

### Gaps
- No official Google help-center page retrieved directly confirms the Oct 9 change; I relied on 9to5Google's paraphrase of Google's doc.
- Age requirements for AI Studio and the Gemini API free tier were not checked. Google's API terms have historically required users to be 18+, so this needs verification before recommending AI Studio to minors.
- Antigravity CLI's free-tier limits and models were not found.
- No Gemini 4 Hydrogen free-tier RPM/RPD numbers were published.

---

## 4. Other consumer free tiers: Grok, Meta AI, Microsoft Copilot, Perplexity, DeepSeek, Kimi, Qwen, GLM, Mistral

### Takeaway
Two Chinese services appear to be the only free consumer tiers offering a near-frontier model. **Kimi K3** is free to try on kimi.com; Moonshot's own benchmarks rank it behind Fable 5 and GPT-5.6 Sol but ahead of Opus 4.8. **DeepSeek** chat (V4.x) is reportedly completely free. Among the rest: Grok free publishes no limits and probably no Grok 4.7 in chat. Meta AI is free with unnamed "Wonder-trained" models. Consumer Copilot free offers a GPT-5 "Smart" mode and Think Deeper. Perplexity free gives 3 Pro Searches a day. Mistral's Vibe (formerly Le Chat) free has unpublished caps.

### Cited Findings
**xAI Grok**
- Free is "$0" with "daily access to Grok" and limited Chat, Imagine and Grok Build; xAI publishes no number. Limited images, no video, no Grok API. **Paid tiers (OUT OF BOUNDS):** Plus $8/mo, Premium $30, Super $100, Ultra $200, per xAI's pricing page as read Oct 25, 2026. [SECONDARY citing OFFICIAL] — [ai-toolbox, updated Nov 24, 2026](https://www.ai-toolbox.co/grok-management-and-productivity/grok-usage-limits-2026)
- Free Chat and Voice limits reset on their own schedule, separate from the paid weekly pool, and "xAI publishes no message count for them". [SECONDARY] — [datallmlab, updated Oct 3, 2026](https://www.datallmlab.com/blog/grok-message-limit.html)
- **Grok 4.7 on free is unconfirmed.** The one route reported is the Grok Build free tier, which defaults to Grok 4.7, with unpublished limits and Grok 4.7 Fast excluded. A November 2026 article says free chat runs "Fast" mode while Expert and Heavy (Grok 4.7) are paid. The free Grok API tier is gone; Grok 4.7 API costs $2/$6 per million tokens. [SECONDARY, conflicting] — [apidog](https://apidog.com/blog/how-to-use-grok-4-7-for-free/); [relayswitch](https://relayswitch.io/blog/grok-free-tier-api)

**Meta AI / Muse**
- **Muse Spark (Apr 8, 2026)** is Meta Superintelligence Labs' first model and powers Meta AI in the app and on meta.ai. Axios reported all versions free, with possible rate limits. [OFFICIAL/PRESS] — [Meta newsroom](https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs-first-model-built-to-prioritize-people/); [Axios](https://www.axios.com/2026/04/08/meta-muse-alexandr-wang)
- **The Muse agent app** launched in Sep 2026 with a free tier. **Muse Wonder** (Oct 12, 2026) is the frontier model, with consumer rollout initially limited to paying subscribers. On **Nov 6, 2026**, Meta rolled out unnamed "specialized" models trained with Wonder to **all** Muse and Meta AI users, adding Active Memory and Active Focus; "subscribers still get Wonder itself for harder tasks". Sources conflict on Muse subscription pricing; one says $20 and $100 tiers. [PRESS] — [Axios, Sep 8, 2026](https://axios.com/2026/09/08/meta-debuts-muse-personal-ai-agent); [Let's Data Science, Nov 7, 2026](https://letsdatascience.com/news/meta-rolls-out-muse-wonder-trained-models-to-muse-and-meta-a-165c6374); [The New Stack](https://thenewstack.io/meta-muse-specialized-models)

**Microsoft Copilot (consumer)**
- The support page (undated) lists modes: Quick response; **Think Deeper**, "powered by the latest reasoning models from OpenAI" (unnamed); **Study and learn**, available to all users and quizzing step by step; **Smart**, which "Uses GPT-5" and is available to all users; and Search. Some modes require sign-in. [OFFICIAL] — [Conversation modes in Microsoft Copilot](https://support.microsoft.com/en-us/Microsoft-Copilot/conversation-modes-in-microsoft-copilot)
- Claude Opus 5.5 and GPT-6 Sol came to "Microsoft Copilot" (Word, Excel, PowerPoint, Chat, Cowork, Copilot Studio) on Sep 22, 2026, and GPT-6 Astra to Copilot Cowork and Studio on Sep 4, 2026. These are enterprise-context posts with "Availability may vary by license", and **no evidence that consumer free users get these models.** [OFFICIAL] — [More models, one Copilot](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035); [GPT-6 Astra in Copilot](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-openai-gpt-6-astra-in-microsoft-copilot/4552808)

**Perplexity**
- The help center plan comparison, as summarized by secondary sources, gives Free **3 Pro Searches/day and 1 Research query/month**, unlimited basic search, and no manual choice of advanced model. Other sites claim about 5/day; treat those as outdated. Pro is $20/mo (OUT OF BOUNDS). [OFFICIAL via SECONDARY] — [Perplexity help center](https://perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you); [thedroidguy](https://thedroidguy.com/perplexity-free-limit-pro-searches-1290308)

**DeepSeek**
- The official site (fetched Dec 15, 2026) lists "DeepSeek V4.1" and "DeepSeek V4" under Research. Its banner says "DeepSeek V4.1 Flash" "has been updated to version V4.1-Flash-1214", with enhanced agent capability for long-horizon tasks. The page gives no chat pricing. [OFFICIAL] — [deepseek.com](https://www.deepseek.com/en/)
- Third-party reviews say the web chat and app are "completely free with no Plus or Pro tier". They disagree on whether chat runs V4-Pro or V4-Flash, and on whether uploads require sign-in. Legacy API names `deepseek-chat` and `deepseek-reasoner` were retired after Jul 24, 2026. [SECONDARY/OFFICIAL] — [TechRadar review](https://techradar.com/pro/deepseek-ai-review); [DeepSeek API news, Apr 24, 2026](https://api-docs.deepseek.com/news/news260424)

**Kimi K3 (Moonshot)**
- **Notebookcheck, Jul 19, 2026 (updated Oct 5):** K3 is available in the Kimi app, on kimi.com, and in Kimi Work desktop; "A free account is enough for a first look". "Moonshot adjusts the exact usage limits in the app." K3 has 2.8T parameters (MoE, 16 of 896 experts active) and a 1M context, and runs at maximum reasoning effort on every request (thorough but slow). Weights were promised "by July 27". In Moonshot's own benchmark table K3 trails Claude Fable 5 and GPT-5.6 Sol but beats Claude Opus 4.8 and GPT-5.5; "Most other figures still come from Moonshot itself." [PRESS] — [Notebookcheck](https://www.notebookcheck.net/Kimi-K3-China-s-giant-AI-is-here-and-anyone-can-try-it-for-free.1346607.0.html); see also [Rest of World](https://restofworld.org/2026/china-moonshot-kimi-k3-free-sovereign-ai/)
- One source describes a free "Adagio" tier with chat, uploads and web search and no card required. [SECONDARY, unverified] — [tech-insider](https://tech-insider.org/kimi-k3-vs-qwen3-8-max-vs-glm-5-2-2026/)

**Qwen (Alibaba) and GLM (Z.ai)**
- Qwen 3.8, including Qwen3.8 Max (reportedly 2.4T parameters), is reported free via Qwen Chat and the Qwen app, with regional allowances and capped free use. GLM-5.2 has a free Z.ai chat/playground, and its weights are on Hugging Face under MIT. [SECONDARY, no primary announcement found] — [tech-insider](https://tech-insider.org/kimi-k3-vs-qwen3-8-max-vs-glm-5-2-2026/); [memeburn](https://memeburn.com/top-3-free-china-ai-models-that-could-beat-chatgpt-gemini-and-claude/); [Product Hunt: Z.ai (undated)](https://www.producthunt.com/products/z-ai)

**Mistral (Le Chat, renamed "Mistral Vibe")**
- The official pricing page says Free gives "limited access to Vibe, including our latest models". The help center says Free has "some daily limitations" that are "indicative and may be subject to change". Le Chat was reportedly renamed Vibe on May 28, 2026. A third-party estimate puts Free at about 25 messages/day. Pro is $14.99/mo ($5.99 students), so it is **OUT OF BOUNDS**. [OFFICIAL/SECONDARY] — [Mistral pricing](https://mistral.ai/en/pricing); [Mistral help](https://help.mistral.ai/en/articles/347532-what-is-the-difference-between-le-chat-free-pro-team-and-enterprise); [zemith](https://www.zemith.com/en/learn/mistral-le-chat-pricing); [CloudZero](https://cloudzero.com/blog/mistral-api-pricing)

### Inferences
- Kimi K3 on kimi.com may be the **highest-capability model reachable on any free consumer chat**, if Moonshot's self-reported benchmarks hold and the free allowance is usable. Its always-max reasoning makes it slow, and limits are unpublished. Data-handling and school-policy concerns about Chinese services (§3010.4.H lets stricter school policies take precedence) may rule it out for some teams.
- Consumer Copilot's free **Study and learn** mode, with GPT-5 Smart and Think Deeper, is a reasonable no-cost tutor for Windows/PowerShell concepts. Its model is older than GPT-6 Luna on paper.
- Perplexity Free suits looking up current CVEs and documentation with citations. It is not a deep tutor.

### Gaps
- No xAI official page confirms which model free Grok chat uses.
- The names of Meta's free "Wonder-trained" models are unknown.
- DeepSeek's free chat model (V4.1 vs V4.1 Flash) and limits are not officially stated.
- No primary Alibaba or Z.ai pages were retrieved for Qwen Chat or Z.ai free limits.

---

## 5. Free API and developer tiers: Groq, OpenRouter, Google AI Studio, GitHub Copilot Free

### Takeaway
Free APIs exist but are tightly rate-limited, and some became tighter in December 2026. **Google AI Studio** (Gemini 4 Hydrogen, free) is the strongest. **Groq** serves gpt-oss-120b and Qwen3.8-27B for free, but its official page now shows about **100 requests/day per model.** **OpenRouter** `:free` models allow 50 requests/day; raising that to 1,000/day requires buying credits, which would make it paid. **GitHub Copilot Free** offers 2,000 completions/month and limited chat with **auto model selection only.**

### Cited Findings
- **Groq official rate-limits page (fetched Dec 15, 2026):** openai/gpt-oss-120b, openai/gpt-oss-20b and qwen/qwen3.8-27b each show 10 RPM / 100 RPD / 8K TPM / 200K TPD; gpt-oss-safeguard-20b shows 3 RPM / 100 RPD. The page text says the table shows "base limits for the Developer plan", which is ambiguous about Free. No Kimi or large Llama chat models are listed. [OFFICIAL] — [Groq rate limits](https://console.groq.com/docs/rate-limits)
- **Earlier figures** (widely cited during 2026) were 30 RPM / 1,000 RPD / 8K TPM / 200K TPD for gpt-oss-120b on Free. A Dec 2026 guide said Free would drop to **100 requests/model/day on Dec 14, 2026**, which matches the current official table. [SECONDARY] — [ActivePieces, Dec 2026](https://www.activepieces.com/blog/groq-free-tier-daily-request-limits-2026-guide); [Groq community](https://community.groq.com/t/is-there-a-free-tier-and-what-are-its-limits/790)
- **OpenRouter:** `:free` model IDs are limited to 20 requests/minute and 50/day, rising to 1,000/day once at least 10 credits have been purchased (lifetime). Failed attempts count, and the counter resets at midnight UTC. A random "openrouter/free" router exists. [OFFICIAL] — [OpenRouter free variants docs](https://www.openrouter.ai/docs/guides/routing/model-variants/free); [OpenRouter free models](https://openrouter.ai/collections/free-models)
- **OpenRouter free roster (unverified snapshots):** a Dec 7, 2026 pull listed about 12 free entries, including Nemotron 3 Ultra, Particle-1, and **Gemma 4 31B** (262K context); another counts 16 `:free` IDs. A `deepseek/deepseek-v4-flash:free` page exists. [SECONDARY, conflicting counts] — [requesty](https://www.requesty.ai/blog/openrouter-free-models); [developersdigest](https://www.developersdigest.tech/models/free-api/openrouter); [OpenRouter DeepSeek V4 Flash free](https://openrouter.ai/deepseek/deepseek-v4-flash:free/apps)
- **Google AI Studio:** see section 3. Gemini 4 Hydrogen, 3.8 Flash, 3.6 Flash and 3.5 Flash-Lite are free, and free-tier data is used to improve products. [OFFICIAL] — [AI Studio pricing](https://aistudio.google.com/docs/pricing)
- **GitHub Copilot Free ($0):** "2,000 completions per month", "Limited chat and agent usage" via GitHub AI Credits, CLI and agent mode included. Per GitHub docs, Free uses "Auto model selection only" and "Copilot Chat skills in IDEs" are "Not available in Copilot Free". The plans page lists a big model catalog (Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2, GPT-6.3 Astra, GPT-6.2 Sol, GPT-6 Luna, Gemini 4 Hydrogen/Neon/Carbon/Argon, Grok 4.7, Kimi K3, and others), but Free cannot pick from it. Copilot Pro is $10/mo (OUT OF BOUNDS). [OFFICIAL] — [GitHub Copilot plans](https://github.com/features/copilot/plans); [GitHub docs: individual plans](https://docs.github.com/en/copilot/concepts/billing/individual-plans)

### Inferences
- For a student comfortable with a Python script or a chat front-end, **AI Studio (Hydrogen) plus Groq (gpt-oss-120b, about 100 requests/day)** is a strong all-free stack. Groq's December cut makes it a supplement, not a primary tool.
- Purchasing $10 of OpenRouter credits to unlock 1,000 requests/day is a payment and is likely "paid" under CP-19. At the default 50/day, OpenRouter's free models are usable but limited.

### Gaps
- Groq's Free plan numbers are not explicitly labeled on the official page; the "Developer plan" wording needs checking in the Groq console.
- No official OpenRouter list of free models dated December 2026.
- The GitHub Copilot Free AI-credit allowance amount is not published on the pages fetched.

---

## 6. Free student and education programs, and the "paid version" ambiguity

### Takeaway
Several programs give students **paid-tier products at zero cost**: Google AI Pro (college only), GitHub Copilot Student, Gemini in Workspace for Education, and Microsoft 365 Copilot Chat for students 13+. CP-19 bans "a paid version of an AI product" without defining whether a paid SKU provided free, or a school-licensed tool, counts. **The rule is ambiguous here.** The safest reading for CyberPatriot is plain consumer free tiers.

### Cited Findings
- **Google AI Pro student offer** (Aug 19, 2026): one free year for **eligible U.S. college students**; AI Plus free for college students outside the U.S. It requires a payment method and auto-renews at $19.99/mo, with a Dec 31, 2026 redemption deadline (per support and secondary summaries). [OFFICIAL] — [Google blog](https://blog.google/products-and-platforms/products/education/back-to-school-2026/); [Google support](https://support.google.com/gemini/answer/16417758); [MacRumors](https://macrumors.com/2026/08/19/students-free-year-google-ai-pro)
- **Gemini in Google Workspace for Education:** the Gemini app is included at no extra cost in all Workspace for Education editions for users of all ages (announced June 2025), with stricter content policies and AI-literacy onboarding for under-18s. Admins can disable it. Google AI Pro for Education is a paid add-on with higher limits. Gemini in Classroom expanded to K-12 students of all ages from Aug 10, 2026. [OFFICIAL] — [Workspace Updates, Jun 20, 2025](https://workspaceupdates.googleblog.com/2025/06/the-gemini-app-is-now-available-for-all-google-workspace-for-education-users.html); [Workspace Updates, Aug 2026](https://workspaceupdates.googleblog.com/2026/08/gemini-in-google-classroom-is-expanding-to-users-of-all-ages-with-contextualized-Gemini-starter-prompts-for-students.html)
- **Microsoft 365 Copilot Chat** is available at no additional cost to students aged 13+ with Microsoft 365 A1/A3/A5 licenses, once admins enable it. Under-13s are excluded. In Nov 2026, admins gained the ability to lock students into the "Study and Learn" experience. Full Microsoft 365 Copilot costs $18/user/mo academic (paid). [OFFICIAL] — [Microsoft Education: Copilot Chat for students 13+](https://techcommunity.microsoft.com/blog/educationblog/microsoft-365-copilot-chat-for-students-13/4440370); [Lock Copilot Chat to Study and Learn](https://techcommunity.microsoft.com/blog/educationblog/lock-copilot-chat-to-study-and-learn-for-students/4576011); [Copilot in education](https://www.microsoft.com/en-us/education/products/copilot-in-education)
- **GitHub Copilot Student:** free for verified students, "Auto model selection only", and "Excludes third-party agents". On Mar 12–13, 2026, GitHub removed self-selection of premium models (GPT-5.4, Claude Opus and Sonnet) from the Student plan. GitHub docs also said new sign-ups for Pro, Pro+, Max and **student plans** were "temporarily paused"; a discussion said the pause still applied as of June 2026. [OFFICIAL/PRESS] — [GitHub docs](https://docs.github.com/en/copilot/concepts/billing/individual-plans); [GitHub changelog, Mar 13, 2026](https://github.blog/changelog/2026-03-13-updates-to-github-copilot-for-students); [The Register, Mar 13, 2026](https://www.theregister.com/2026/03/13/microsoft_github_removes_models_student_plan/); [GitHub community discussion](https://github.com/orgs/community/discussions/189268)
- **Claude for Education** is an institutional plan at discounted rates; no free individual student plan is listed. [OFFICIAL] — [Claude pricing](https://claude.com/pricing)
- **CP-19 text:** competitors may NOT, at any time, "Use a paid version of an AI product in connection with the competition"; outside rounds, "teams may use UNPAID AI tools for training and skill development". The rationale cites unequal "access to capable AI tools varies significantly by school and organization policies and cost". §3010.4.H says stricter school policies take precedence. [OFFICIAL] — [CP-19 Rules Book §3010.4](https://www.uscyberpatriot.org/app/uploads/2026/09/CP19_RulesBook_Final-_-2-Sep-2026.pdf)

### Inferences
- **Ambiguity, not resolved here:** (a) Google AI Pro via the student offer is the same paid product, free for a year and set to auto-bill. Many would read it as a "paid version" even at $0 to the student. (b) School-licensed tools (Gemini for Education, M365 Copilot Chat) are $0 to the student but bundled into licenses the school pays for. The rule's cost-equity rationale cuts against them, while the "UNPAID" wording arguably favors them. (c) GitHub Copilot Student is a distinct free plan, not a discounted paid one, and is probably closest to "unpaid", but it is still a gift of a paid-tier service.
- Teams wanting zero rule risk should use consumer free tiers or self-hosted open-weight models, and ask the CyberPatriot Program Office about student and school programs.

### Gaps
- Whether GitHub student-plan sign-ups are still paused in Dec 2026 is not confirmed.
- High-school eligibility for GitHub Education and Copilot Student was not verified on the fetched pages.
- No CyberPatriot Program Office guidance on these programs was found.

---

## 7. Open-weight models runnable locally for free: which are strongest, and what hardware?

### Takeaway
On a single consumer GPU, the most-cited picks are **Qwen3.8-27B** (24 GB GPU or 32 GB Mac), **gpt-oss-20b** (16 GB), **Gemma 4 12B** (16 GB) and **Gemma 4 31B** (about 32 GB at 8-bit). **gpt-oss-120b** needs about 80 GB (a single H100-class card or a large unified-memory Mac). Frontier open-weight models (Kimi K3 at 2.8T, DeepSeek V4.x, GLM-5.2, Qwen3.8 Max) are far beyond home hardware. Students can reach some of them free through hosted chats or APIs.

### Cited Findings
- **gpt-oss-120b:** 117B total and 5.1B active parameters, Apache 2.0; "fits into a single H100 GPU". [OFFICIAL] — [OpenAI gpt-oss model page](https://developers.openai.com/docs/models/gpt-oss)
- **gpt-oss-20b** runs in about 16 GB of memory (OpenAI's figure as quoted by guides), and gpt-oss-120b fits one 80 GB GPU thanks to MXFP4 4-bit expert weights. [SECONDARY citing OpenAI] — [Hugging Face community blog](https://huggingface.co/blog/daya-shankar/open-source-llm-models-to-run-locally); [Groq day-zero gpt-oss post](https://groq.com/blog/day-zero-support-for-openai-open-models)
- **Qwen3.8-27B** is the most-cited pick for a 24 GB GPU or 32 GB Mac. One guide says it ranks #1 of 142 open models in its size class on the Artificial Analysis index (single source). Most sources list it as Apache 2.0, though one lists a "Qwen3.8-Flash-Next" under a community license. It is also free on Groq (qwen/qwen3.8-27b). [SECONDARY] — [sysart](https://sysart.consulting/insights/best-open-weight-llms-2026/); [dreaming.press, Sep 2026](https://dreaming.press/posts/open-source-llm-leaderboard-september-2026-run-locally.html); [OFFICIAL] — [Groq rate limits](https://console.groq.com/docs/rate-limits)
- **Gemma 4** spans edge sizes up to 31B. The 31B model is about 62 GB at 16-bit and roughly half at 8-bit, and the 12B fits 16 GB machines. Gemma 4 31B is also on OpenRouter's free list (secondary). [SECONDARY] — [techverdict](https://www.techverdict.io/articles/best-free-local-llm-2026); [Hugging Face community blog](https://huggingface.co/blog/daya-shankar/open-source-llm-models-to-run-locally)
- **Frontier open weights:** Kimi K3 has 2.8T parameters, with weights promised by Jul 27, 2026. GLM-5.2 weights are on Hugging Face under MIT, "need your own GPU". [PRESS/SECONDARY] — [Notebookcheck](https://www.notebookcheck.net/Kimi-K3-China-s-giant-AI-is-here-and-anyone-can-try-it-for-free.1346607.0.html); [tech-insider](https://tech-insider.org/kimi-k3-vs-qwen3-8-max-vs-glm-5-2-2026/)
- **Quality caution:** several local-LLM guides are SEO content with future-dated titles (e.g., "2027") and unverifiable benchmarks. [SECONDARY] — [techverdict](https://www.techverdict.io/articles/best-free-local-llm-2026); [layer3labs](https://www.layer3labs.io/guides/best-local-llms)

### Inferences
- For a typical student laptop (16 GB RAM, no big GPU), **gpt-oss-20b** or **Gemma 4 12B** via Ollama or LM Studio is the realistic local option. They are fine for explaining commands and concepts but noticeably weaker than Sonnet 5.5 or GPT-6 Luna. A gaming PC with a 24 GB GPU can run **Qwen3.8-27B**, likely the best local choice.
- Local models are the cleanest fit for "UNPAID" (no vendor, no account), and they keep practice-image data off third-party servers. CP-19 still bans pasting competition material into any AI tool and bans AI-assisted scripts in rounds.

### Gaps
- No official Qwen, Gemma 4, Meta or Muse model cards were fetched. Hardware figures for those come from secondary guides.
- Whether Meta released any Muse weights openly (Llama successor) was not established.
- Whether Kimi K3 weights actually shipped, and under what license, was not confirmed.

---

## 8. Independent comparisons of free tiers (late 2026), and overall pick for CyberPatriot study

### Takeaway
I found **no rigorous late-2026 head-to-head of free tiers from major tech press**. Available roundups are mostly SEO sites. They broadly agree: ChatGPT or Gemini is best overall for breadth, Claude is best for writing and reasoning but has the tightest limits, and Perplexity is best for sourced research. Most predate or ignore the Oct 9 Gemini downgrade. Based on official model allocations, the strongest free option for CyberPatriot study is Claude Free (Sonnet 5.5) for depth, backed by ChatGPT Free (GPT-6 Luna, unlimited) for volume and Google AI Studio (Gemini 4 Hydrogen) as a free API or playground. This ranking is my inference.

### Cited Findings
- Roundups: some favor ChatGPT (unlimited text, web search, uploads, image creation) and others Gemini ("the most generous free tier of the big providers"). Claude is the writing pick with "the tightest limits among the big three", and Perplexity is the research pick. Several cite unverifiable details, such as conflicting Claude context windows. [SECONDARY, low reliability] — [aibusinessweekly](https://aibusinessweekly.net/p/best-free-ai-chatbot); [admix](https://admix.software/blog/best-free-ai-chatbots); [SmashingApps](https://www.smashingapps.com/best-ai-chatbots-2026/); [aisimply](https://aisimply-blog.github.io/blog/best-free-ai-chatbots.html)
- Tom's Guide ran "Google is taking away free access to these Gemini models — try these 7 free alternatives instead" around the Oct 2026 change; the body could not be retrieved. [PRESS] — [Tom's Guide](https://www.tomsguide.com/ai/google-is-taking-away-free-access-to-these-gemini-models-try-these-7-free-alternatives-instead)
- Engadget's Aug 12, 2026 explainer is the most reputable press piece on a single free tier (ChatGPT), but it predates GPT-6. [PRESS] — [Engadget](https://engadget.com/2234173/chatgpt-free-features-2026)

### Inferences: free-tier quick reference (as of Dec 15, 2026)
| Free option | Model(s) a free user gets | Limits | Reasoning / files / code / web | CyberPatriot fit (inferred) |
|---|---|---|---|---|
| **Claude Free** | Sonnet 5.5 (+ Haiku); cyber "higher-risk" prompts fall back to Sonnet 5 | 5-hr + weekly, unpublished | Medium effort; uploads; code execution; web search; Projects (5) | **Best depth** for scripts, configs, explanations; limited volume |
| **ChatGPT Free** | GPT-6 Luna (pricing page/release notes) vs GPT-5.6 Luna (FAQ); GPT-5 Thinking Mini | Unlimited text; separate caps on uploads/analysis/images | Think button; uploads; limited data analysis; web search; limited Codex | **Best volume**; good all-rounder |
| **Google AI Studio (free tier)** | Gemini 4 Hydrogen, 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite | Per-model RPM/RPD, unpublished for Hydrogen | Playground; data used for training | Strongest free Google model; check age terms |
| **Gemini app Free** | Auto; mostly 3.5 Flash-Lite (since Oct 9, 2026) | 5-hr/weekly budget (secondary) | Free agent/Tasks (Hydrogen 4) in some regions, 18+ | Weak for depth now |
| **Kimi (kimi.com)** | Kimi K3 (Moonshot benchmarks: near frontier) | Unpublished | Max reasoning; uploads; web (secondary) | Possibly strongest free model; slow; data/policy concerns |
| **DeepSeek chat** | V4.1 / V4.1 Flash (unconfirmed which) | Reportedly free, no paid tier | Uploads/search (conflicting) | Strong, free; data/policy concerns |
| **MS Copilot (consumer)** | Smart = GPT-5; Think Deeper = unnamed OpenAI reasoning model | Not published | Study and learn mode | Decent tutor; older model |
| **Grok Free** | Unnamed (likely Fast); Grok 4.7 only via Grok Build free (unconfirmed) | Unpublished | — | Unclear |
| **Meta AI / Muse Free** | Unnamed Wonder-trained models (Nov 6, 2026) | Unpublished | — | Unclear |
| **Perplexity Free** | Auto "Best" | 3 Pro Searches/day; 1 Research/mo | Citations | Lookup tool, not tutor |
| **Groq API free** | gpt-oss-120b, gpt-oss-20b, qwen3.8-27b | ~10 RPM / 100 RPD per model (Dec 2026) | API only | Supplement |
| **Local** | gpt-oss-20b, Gemma 4 12B/31B, Qwen3.8-27B, gpt-oss-120b (80 GB) | Hardware-bound | Offline | Cleanest "unpaid" fit; weaker |
| OUT OF BOUNDS (paid) | ChatGPT Go $8, Google AI Plus $4.99 (Hydrogen), Grok Plus $8, Mistral Pro $14.99, Copilot Pro $10, Perplexity Pro $20, OpenRouter credits | — | — | Prohibited by §3010.4 |

- For Cisco CCNA and Packet Tracer topics specifically, no free-tier-specific evaluation was found. Pick on model strength: Sonnet 5.5 > GPT-6 Luna > Gemini 3.5 Flash-Lite, per tier positioning. This ordering is inferred, not measured.

### Gaps
- No reputable tech-press free-tier shootout dated Oct–Dec 2026 was found.
- No benchmark directly compares the free-tier models against each other (Sonnet 5.5 vs GPT-6 Luna vs Gemini 3.5 Flash-Lite vs Kimi K3) on cybersecurity or networking tasks.
- Verification status of names the coordinator supplied: GPT-6.3 Astra and GPT-6.2 Sol are paid-only (the GitHub catalog lists both; release notes show GPT-6.2 for paid plans only). Gemini 4 Neon, Carbon and Argon are confirmed paid-only. Gemini 4 Hydrogen is confirmed free only in AI Studio and the API. Haiku 5.5 appears in GitHub's catalog but is not confirmed on Claude Free. Grok 4.7 is confirmed as an API model but not confirmed for free chat. Kimi K3 is confirmed free to try. Qwen 3.8 is confirmed (Qwen3.8-27B on Groq). GLM-5.2 is confirmed only by secondary sources. Muse Spark and Muse Wonder are confirmed by Meta and press.
