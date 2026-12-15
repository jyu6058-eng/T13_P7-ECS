# Model access through Google Antigravity and other coding/agent tools, per plan (as of Dec 15, 2026)

Scope and method: All pages were fetched or searched on **Dec 15, 2026** unless stated. Labels: [OFFICIAL] = vendor page, docs, changelog or blog; [PRESS] = established tech press (9to5Google etc.); [SECONDARY] = blogs/aggregators; [SNIPPET] = only a search-result snippet or headline was seen, not the full page. Most official Antigravity pages (pricing, models, plans, FAQ, terms) carry **no "last updated" date**, so "current as of Dec 15" means "what the live page said when fetched."

**Bottom line for the report writer:** The user's claim is **partly right**. Gemini 4 Carbon **is** in Antigravity, but only on **paid** plans: AI Ultra since **Nov 10, 2026** and paid **Google AI Pro ($19.99) since Nov 23, 2026**. Carbon is **not** on the Free or AI Plus tiers. **Free Antigravity gets only Gemini 4 Hydrogen.** Antigravity is also **closed to users under 18**, which rules out most CyberPatriot competitors even on the free tier. The earlier line "Pro gets Neon in Antigravity, Carbon is Ultra-only" is **outdated for Antigravity**. It is **still correct for the Gemini app**, where Carbon remains Ultra-only. Pro also gets Carbon in AI Mode in Search.

---

## 1. Which Gemini models can be selected in Antigravity (IDE, app and CLI) on each plan, is Carbon included and since when, and what quotas apply?

### Takeaway
On Dec 15, 2026 the official Antigravity docs give these model sets:
- **Free and AI Plus ($4.99):** Gemini 4 Hydrogen only, with a quota that refreshes weekly.
- **Paid AI Pro ($19.99):** Gemini 4 Neon (the default), Gemini 4 Carbon, Gemini 4 Hydrogen and the Orchestrator, plus Claude models. The quota refreshes every 5 hours, up to a weekly cap.
- **AI Ultra:** the same models with the highest quotas.

Carbon reached Ultra on **Nov 10, 2026** and paid Pro on **Nov 23, 2026**. Standard AI Pro trials do not get Carbon. Trials bundled with an "eligible premium device" do. Google publishes no numeric quotas.

### Cited Findings

**Per-plan model table (official docs, undated, fetched Dec 15, 2026)**

| Model | Free & AI Plus | AI Pro (paid, or eligible premium-device trial) | AI Ultra | Enterprise/Business |
|---|---|---|---|---|
| Gemini 4 Hydrogen | Yes (default) | Yes | Yes | Yes |
| Gemini 4 Neon | No | Yes (default for new chats) | Yes | Yes |
| **Gemini 4 Carbon** | **No** | **Yes** | Yes | Yes |
| Orchestrator | No | Yes | Yes | Yes (fixed to Carbon planner + Hydrogen executor, High) |
| Gemini 4 Argon | No | No | No | Yes |
| Gemini 3.8 / 3.7 / 3.6 Flash, 3.1 Pro | No | No | No | Yes |
| Claude Sonnet 5.5 / Opus 5.5 (thinking) | No | Yes (non-trial only) | Yes | Yes (admin opt-in, per-token billing) |

Source: [Antigravity docs: Choose a model](https://antigravity.google/docs/models/) [OFFICIAL]. The page says "Gemini 4 Neon isn't available on Free and Plus plans." It also says Hydrogen is the default "for Free, Plus, and standard Pro trial accounts."

**Pricing and plans pages (official, undated, fetched Dec 15, 2026)**
- **Individual (free, $0/month):** "Experience Antigravity without a subscription plan." It includes the app, CLI, IDE extension and Python SDK, with "a baseline quota that refreshes weekly." The only model listed is Gemini 4 Hydrogen. — [Antigravity pricing](https://antigravity.google/pricing) [OFFICIAL]
- **Google AI Pro:**
  - Quota: "Generous agent quota refreshed every 5 hours and higher weekly limits."
  - Adds `/boost` deep reasoning, multi-agent teamwork, Remote Control and optional AI-credit overages.
  - Models: Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Hydrogen, Orchestrator, Claude Sonnet 5.5 (thinking) and Claude Opus 5.5 (thinking).
  - Footnote 2: Neon, Carbon and Orchestrator need "a paid Pro plan or an eligible premium-device trial."
  - Footnote 3: Claude models are limited to non-trial Pro subscriptions.
  - Source: [Antigravity pricing](https://antigravity.google/pricing) [OFFICIAL]
- **Google AI Ultra:** "Highest agent quota refreshed every 5 hours and maximum weekly limits." It includes Neon, Carbon, Orchestrator and "full access to third-party partner models." — [Antigravity pricing](https://antigravity.google/pricing) [OFFICIAL]
- **Plans doc, Free and AI Plus (grouped together on the page):** "A meaningful quota, refreshed weekly," a weekly rate limit, and Gemini 4 Hydrogen. — [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **Plans doc, AI Pro (paid):**
  - "A high, generous quota, refreshed every five hours until the weekly limit is reached."
  - "A higher weekly rate limit."
  - "Access to frontier Gemini models—including Gemini 4 Neon, Gemini 4 Carbon, and Gemini 4 Hydrogen—within your shared Gemini quota."
  - Source: [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **Plans doc, AI Pro trial:** "A lower quota entitlement and a more limited set of models (including Gemini 4 Hydrogen)," subject to capacity. — [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **Plans doc, AI Ultra:** "The highest, most generous quota, refreshed every five hours." It has "The highest weekly rate limits" and "Full access to frontier Gemini models and third-party partner models." — [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **Plans doc, all plans:** "Unlimited Tab completions" and "Access to all product features, such as scheduled tasks and the CLI." — [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **AI credits:** Pro and Ultra can buy AI credits for use beyond quota, billed at Gemini Enterprise consumption pricing. An "Enable AI credit overages" switch controls this, and plan quota is always used first. — [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **Bring your own key:** "Bring your own Gemini API key" works for personal Google Accounts only and is billed at Gemini Developer API rates. It is not supported for Workspace or enterprise accounts. — [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **No published numbers:** The pages give no numeric limits. Limits "vary by plan, trial status, and task complexity" and "are subject to modification." — [Antigravity pricing](https://antigravity.google/pricing); [Antigravity docs: Plans](https://antigravity.google/docs/plans) [OFFICIAL]
- **Separate Claude tracking:** The usage view tracks weekly and five-hour limits **separately for Gemini models and Claude models**. — [Antigravity docs: Choose a model](https://antigravity.google/docs/models/) [OFFICIAL]

**Timeline of Carbon (and related) access in Antigravity**
- **Oct 15, 2026:** Gemini 4 Argon rolled out to Antigravity for AI Pro subscribers. — [9to5Google headline](https://9to5google.com/2026/10/15/gemini-4-argon-is-now-rolling-out-to-googles-antigravity-for-ai-pro-subscribers/) [PRESS, SNIPPET/headline only]
- **Nov 10, 2026:** Carbon launched in Antigravity for **Ultra only**. The Antigravity blog says: "Starting today, Google AI Ultra subscribers can build with Gemini 4 Carbon in the Antigravity App," and names the CLI and IDE extensions as well. Enterprises get access via Gemini for business. The post does not mention Free, AI Plus or AI Pro. The same post launched `/swarm` "in preview across the Antigravity App and CLI." — [Antigravity blog, Nov 10, 2026](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) [OFFICIAL]
- **Nov 10, 2026, Google's main blog:** Carbon is "rolling out to all Google AI Ultra subscribers" in Antigravity, and is available through the API "for all paying developers and enterprises." — [Google blog: Gemini 4 Carbon is now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) [OFFICIAL]
- **Nov 10 to 18, 2026, official changelog entries:**
  - Nov 10: model launch, Carbon, "our strongest model for long-horizon software engineering."
  - Nov 11, v2.31.2: "you can now choose Gemini 4 Carbon at low, medium, or high thinking levels."
  - Nov 12: Hydrogen launch.
  - Nov 18: Neon launch, available on "Google AI Ultra, Google AI Pro, and Gemini Enterprise," and the "default model if you haven't chosen one."
  - Nov 20, v2.34.0: "Gemini 4 Neon and Orchestrator (Neon) are now available for eligible paid consumer plans."
  - Source: [Antigravity changelog](https://antigravity.google/docs/changelog.md) [OFFICIAL]
- **Nov 23, 2026: Carbon expanded to paid AI Pro.** 9to5Google's headline is "Gemini 4 Carbon is now available in Google Antigravity for AI Pro." Paid AI Pro ($19.99/mo) users "now have access to Carbon," which had required AI Ultra ($99.99/mo). Google said it is "upgrading models across tiers" and "resetting Gemini quotas for everyone on Antigravity." The article cites Varun Mohan's X post as Google's announcement. — [9to5Google, Nov 23, 2026, Abner Li](https://9to5google.com/?p=739719) [PRESS]
- **TestingCatalog (Nov 24, 2026) quotes the Nov 23 X post:**
  - "Paid Pro users will now have access to Carbon and Hydrogen will be available to all users as promised!"
  - "some users may see the reset before Carbon shows up in their model list" (a staged rollout).
  - Paid Pro's separate Argon quota bucket was dropped and folded into the general Gemini bucket.
  - "Banked resets are in the works."
  - Source: [TestingCatalog](https://www.testingcatalog.com/google-adds-task-checklists-to-antigravity-and-carbon-for-pro.md) [PRESS/SECONDARY]
- **ChromeGeek (updated Nov 24, 2026) agrees:** Carbon on paid Pro since the Nov 23 announcement, unavailable on free, and Hydrogen for free users. It adds that Google has not said AI Pro gets Carbon in the Gemini app. — [ChromeGeek](https://www.chromegeek.com/gemini-4-carbon-antigravity-ai-pro/) [SECONDARY]
- **Nov 30, 2026:** Argon and Gemini 3.8 Flash were scheduled to leave consumer Antigravity on this date. — [9to5Google, Nov 23](https://9to5google.com/?p=739719) [PRESS]
  - SmartScope's Nov 25 table also listed GPT-OSS-120b and "Claude 4.6" for removal that day.
  - Its Dec 10 re-check shows Argon as Enterprise-only and Carbon as available on paid Pro.
  - It says the date Carbon was added to Pro "is unconfirmed" from the official table, which has no revision date.
  - Source: [SmartScope, Nov 25 / verified Dec 10, 2026](https://smartscope.blog/en/blog/antigravity-ai-pro-supports-carbon-neon-argon-ends-2026/) [SECONDARY]
- **Nov 30, 2026, v2.37.0:** The model selector can "group models that are not included in your current plan under an upgrade prompt," and View Usage highlights "any quota with 20% or less remaining." — [Antigravity changelog](https://antigravity.google/docs/changelog.md) [OFFICIAL]
- **Dec 3, 2026, v2.38.0:** A quota indicator toggle "is available by default on personal plans." — [Antigravity changelog](https://antigravity.google/docs/changelog.md) [OFFICIAL]
- **Dec 11, 2026, v2.40.0:** Org admin policies now cover "allowed models in Antigravity." — [Antigravity changelog](https://antigravity.google/docs/changelog.md) [OFFICIAL]

**Conflicting official page (stale)**
- The Google AI plans page still words the Antigravity benefits this way:
  - AI Pro: "Expanded rate limits and access to Gemini 4 **Neon** in Google Antigravity."
  - AI Ultra: "Higher rate limits and access to Gemini 4 **Carbon** and Gemini 4 Neon in Google Antigravity."
  - "Agent requests": Limited (Free), Limited (AI Plus), Expanded (AI Pro), Higher (Ultra 5x), Highest (Ultra 20x).
  - The per-plan markers on the comparison rows for Carbon, Neon and Hydrogen did not survive text extraction.
  - Source: [Google AI plans](https://gemini.google/subscriptions/) [OFFICIAL]
  - This contradicts antigravity.google's pricing, models and plans pages, which list Carbon for Pro.

**Trials**
- Pixel 11 Pro, Pro XL and Pro Fold come with 6 months of Google AI Pro. — [Google One offers for Pixel](https://support.google.com/gemini/answer/13529884) [OFFICIAL, SNIPPET]
- Android Authority reports that Googlebooks come with 12 months, and that trial users are kept off some top Antigravity models (Argon and the Claude models). — [Android Authority](https://androidauthority.com/google-ai-pro-trial-paid-features-gap-3724383) [PRESS, SNIPPET]
- No official page says which devices count as "eligible premium devices." — [SmartScope](https://smartscope.blog/en/blog/antigravity-ai-pro-supports-carbon-neon-argon-ends-2026/) [SECONDARY]

**CLI and Gemini CLI**
- The Antigravity CLI is in every plan's feature list, free included. The Carbon launch post names the CLI as a Carbon surface for Ultra. — [Antigravity pricing](https://antigravity.google/pricing); [Antigravity blog, Nov 10](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) [OFFICIAL]
- The legacy Gemini CLI quota page carries this banner: "Gemini CLI was replaced by Antigravity CLI on June 18th, 2026" for unpaid and Google One users. — [Gemini CLI quotas](https://geminicli.com/docs/resources/quota-and-pricing) [OFFICIAL; from prior research notes, not re-fetched]

**Workspace accounts**
- "Google Workspace plans don't currently include Antigravity plans, higher rate limits, or AI credits." Workspace sign-ins get "a limited starter quota." — [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL]

### Inferences
- **For a free personal account, Antigravity's best model is Gemini 4 Hydrogen.** That is the same model already free in AI Studio, so Antigravity adds an agentic IDE/CLI harness, not a stronger model. The best free option does not change, and the under-18 bar (Q5) excludes most competitors anyway.
- **AI Plus ($4.99) appears to add nothing over Free in Antigravity.** Both are grouped as "Free/Plus" with Hydrogen and a weekly quota, and the plans page rates both "Limited." This is inferred from the grouping, not from an explicit statement.
- **The Nov 23 expansion makes Google AI Pro a stronger $20 coding bundle than the earlier notes said.** Within one shared (unpublished) quota it gets Carbon, Neon, Hydrogen and Orchestrator, plus Claude Opus 5.5 and Sonnet 5.5 on a separate Claude meter. This bundle exists only in Antigravity, not in the Gemini app.
- The gemini.google/subscriptions FAQ wording ("Neon in Google Antigravity" for Pro) is almost certainly stale. It predates Nov 23, and the Antigravity product's own docs are more specific and agree with press.

### Gaps
- **No first-party Google blog post or changelog line for the Nov 23 Carbon-to-Pro change was found.** The evidence is the X post as reported by 9to5Google and TestingCatalog, plus the current (undated) official pricing, models and plans pages. Only the first ~100k of ~806k characters of the changelog were read. The Nov 23 v2.35.0 entry in that range mentions Orchestrator thinking defaults, not Carbon.
- No numeric quotas exist for any tier: requests, tokens, Carbon-specific caps, or the size of the weekly limit.
- I could not confirm whether the Aug 2026 college-student "free year of AI Pro" counts as a "trial" (Hydrogen-only, lower quota) or as "paid Pro" (Carbon) in Antigravity. SmartScope says promotional trials get limited models, but that is secondary.
- The exact list of "eligible premium devices" is not published.

---

## 2. Does Antigravity offer non-Google models (Claude, GPT-OSS, etc.), and on which tiers?

### Takeaway
Yes. **Claude Sonnet 5.5 (thinking) and Claude Opus 5.5 (thinking)** are in consumer Antigravity on **paid, non-trial AI Pro and on Ultra only**. They are not on Free, AI Plus or trials. GPT-OSS-120b was scheduled for removal on Nov 30, 2026 and is no longer listed. No Fable, GPT-6.x or Grok models appear. A $0 user therefore cannot reach Claude through Antigravity.

### Cited Findings
- **Docs model list:** The only third-party models are "Claude Sonnet 5.5 (thinking)" and "Claude Opus 5.5 (thinking)." They are marked "No" for Free & Plus, "Yes (non-trial only)" for AI Pro, "Yes" for Ultra and "Yes" for Enterprise. GPT-OSS does not appear. — [Antigravity docs: Choose a model](https://antigravity.google/docs/models/) [OFFICIAL]
- **Pricing page:**
  - Footnote 3: "Claude models are available only on non-trial Google AI Pro subscriptions."
  - Ultra gets "full access to third-party partner models."
  - Business: Claude Sonnet 5.5 and Opus 5.5 "require administrator opt-in and are billed per token" across four thinking levels ("low, medium, high, and max").
  - Source: [Antigravity pricing](https://antigravity.google/pricing) [OFFICIAL]
- **Orchestrator options:**
  - Planner: Gemini 4 Neon (default), Gemini 4 Carbon or **Claude Opus 5.5**.
  - Executor: Gemini 4 Hydrogen (default), Gemini 4 Neon or **Claude Sonnet 5.5**.
  - "Custom planner and executor selection is available on Google AI Pro and Ultra only."
  - Source: [Antigravity docs: Choose a model](https://antigravity.google/docs/models/) [OFFICIAL]
- **Data terms for Claude:** Anthropic models under the consumer version of Antigravity "require telemetry to be enabled," are ineligible for Zero Data Retention, and are subject to a 30-day safety retention period by the provider. — [Antigravity Additional Terms §5](https://antigravity.google/terms?hl=en) [OFFICIAL]
- **Removals:** SmartScope's Nov 25 table listed "GPT-OSS-120b" and "Claude 4.6" (with Argon and 3.8 Flash) for removal on Nov 30, 2026. Its Dec 10 re-check drops them. — [SmartScope](https://smartscope.blog/en/blog/antigravity-ai-pro-supports-carbon-neon-argon-ends-2026/) [SECONDARY]
- **Third-Party Agents (pilot):** This is a separate Google AI plans row. Footnote 12 says it is for AI Ultra plan managers only and is a pilot subject to change. — [Google AI plans](https://gemini.google/subscriptions/) [OFFICIAL]
- **Credential rule:** "you may not use Antigravity entitlements or credentials (such as OAuth tokens) directly inside third-party software." The FAQ gives Claude Code as an example and also bans using the harness "as a raw model proxy." — [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL]

### Inferences
- Through Antigravity, a $19.99 Google AI Pro subscriber gets **Claude Opus 5.5 plus Gemini 4 Carbon** in one tool. That matches or beats Claude Pro's model set for coding, but Claude Pro's chat app and Fable-on-credits are not part of it. It gives **no route to Fable 5.2, GPT-6.3 Astra or Grok**.
- A free Antigravity user gets **no** third-party models.

### Gaps
- No Claude-specific numeric limit is published for Pro or Ultra in Antigravity. The docs say only that Claude has its own 5-hour and weekly meters.
- The consumer model selector shows no effort levels for Claude, so how much reasoning consumer Claude gets in Antigravity is unknown.

---

## 3. Do other Google surfaces give Carbon to Pro or free users? Is Carbon now in the Gemini app for Pro?

### Takeaway
No change was found since mid-November. **Carbon in the Gemini app is still Ultra-only.** AI Pro gets Carbon in **AI Mode in Search** (select countries) and in **Antigravity**. In AI Studio, Pro gets Neon, not Carbon. The API free tier excludes Carbon, and no evidence was found of Carbon in Jules, Firebase Studio, Colab, NotebookLM or Gemini in Chrome. The **only $0 routes to Carbon** are application-based programs for scientists and for cyber defenders (Fairwind).

### Cited Findings
- **Gemini app at launch (Nov 10, 2026):** 9to5Google's headline is "Gemini 4 Carbon rolling out to Gemini app for AI Ultra, Argon remains." It reports that "AI Ultra subscribers can now access Carbon in the Gemini app, AI Mode, and Antigravity" and "Argon (AI Pro and up) will remain available." — [9to5Google, Nov 10, 2026](https://9to5google.com/2026/11/10/gemini-app-4-carbon/) [PRESS]
- **Gemini app now (plans page, fetched Dec 15):**
  - The Ultra card says "Gemini 4 Carbon for coding & complex work."
  - The Pro card says "Gemini 4 Neon for deeper analysis."
  - The Pro FAQ says "Get access to the Gemini 4 Carbon model in AI Mode," and the Ultra FAQ says "Higher access to the Gemini 4 Carbon model in AI Mode."
  - Footnote 9: Carbon in AI Mode is available in select countries.
  - Free and AI Plus list no Carbon at all.
  - Source: [Google AI plans](https://gemini.google/subscriptions/) [OFFICIAL]
- **Release notes, Nov 1 to Dec 15, 2026:** There is **no Carbon or Neon entry** in the portion read (the first 100k of 169k characters). Entries in that window cover Tasks on "Hydrogen 4" (Nov 17, free), Mac computer use (Nov 19, Plus/Pro/Ultra) and the new Gemini agent (Dec 14, free in some countries). — [Gemini Apps release notes](https://gemini.google/release-notes/) [OFFICIAL]
- ChromeGeek (Nov 24) says the Nov 23 change "is about Antigravity" and that Google has not said AI Pro gets Carbon in the Gemini app. — [ChromeGeek](https://www.chromegeek.com/gemini-4-carbon-antigravity-ai-pro/) [SECONDARY]
- **AI Studio:**
  - The Pro FAQ says "AI Studio with expanded limits to prototype, experiment, and build with our Gemini 4 Neon model."
  - The Ultra FAQ says "...with our Gemini 4 Carbon and Gemini 4 Neon models."
  - Footnote 13: AI Studio "is only available to users aged 18 and over."
  - Source: [Google AI plans](https://gemini.google/subscriptions/) [OFFICIAL]
- **Gemini API:** Carbon is "available via the API in Google AI Studio and Gemini for business for all paying developers and enterprises." The intro price is $2/$10 per million tokens, rising to $4/$20 after Nov 30, 2026. — [Google blog, Nov 10, 2026](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) [OFFICIAL]
- **Gemini API free tier:** Earlier research found that the AI Studio pricing page lists Carbon, Neon and Argon as not available on the free tier. — [AI Studio pricing](https://aistudio.google.com/docs/pricing) [OFFICIAL; from prior notes]
- **Antigravity Managed Agent API, free tier:** A developer reported Carbon and Argon returning HTTP 429 with zero free-tier quota from Nov 12, 2026. A reply (not identified as Google staff, Nov 18) says "Both Gemini 4 Argon and Gemini 4 Carbon are listed as not available on the Free tier," and that the default is now Hydrogen. — [Google AI Developers Forum](https://discuss.ai.google.dev/t/question-about-free-tier-model-availability-for-gemini-4-argon-and-carbon-in-the-antigravity-managed-agent-api/199769) [COMMUNITY]
- **Free programs (application-based):**
  - "scientists and researchers can apply for a chance to get access to both Argon and Carbon" via "Antigravity's highest usage tier free of charge for 6 months."
  - Cyber defenders can apply to the **Fairwind Program** for "access to Carbon for cyber on a rolling basis." Cost terms are not stated.
  - Source: [Google blog, Nov 10](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/); [Antigravity blog, Nov 10](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) [OFFICIAL]
- **Jules (undated page, apparently stale):**
  - Base plan: 15 daily tasks, 3 concurrent, Gemini 2.5 Pro.
  - Jules in Pro: 100 daily tasks and 15 concurrent, with "Higher access to the latest model (starting with Gemini 3 Pro)."
  - Jules in Ultra: 300 daily tasks and 60 concurrent.
  - No Gemini 4 model is named. Users "must be 18 years of age or older."
  - Source: [Jules usage limits](https://jules.google/docs/usage-limits/) [OFFICIAL]
- **Not mentioned:** The Nov 10 Carbon launch post does not mention Vertex, Jules, Firebase, Colab, NotebookLM or Chrome. — [Google blog, Nov 10](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) [OFFICIAL]

### Inferences
- For a free user in December 2026, **no general-purpose Google surface offers Carbon.** For AI Pro, Carbon is limited to AI Mode in Search and Antigravity.
- The Fairwind and scientist programs are aimed at professional defenders and researchers, not high-school students. Antigravity and AI Studio are 18+ in any case. They are not a realistic CyberPatriot route.

### Gaps
- The second part of the Gemini release notes page (characters 100k to 169k) was not read. The Dec 15 plans page still shows Carbon as Ultra-only in the app, so a missed change is unlikely.
- The Jules page names no Gemini 4 model, so Jules's current models per tier are unknown.
- No source was found for Carbon in Firebase Studio, Colab, NotebookLM or Gemini in Chrome. Absence of evidence is not proof of absence.
- The date Carbon reached AI Mode for Pro (launch-day coverage said Ultra) was not found.

---

## 4. What reasoning or effort levels can each tier use for Carbon in Antigravity?

### Takeaway
Carbon in Antigravity offers **Low, Medium and High** thinking levels, with no "Extra" level. That has been the case since **Nov 11, 2026**. The docs restrict the levels by tier for no plan: any plan that has Carbon (paid Pro, eligible trial, Ultra, Enterprise) gets the same three levels. Free and Plus have no Carbon. Their Hydrogen offers up to four levels.

### Cited Findings
- **Levels per model (docs):**
  - Gemini 4 Carbon: Low, Medium, High.
  - Gemini 4 Neon: Low, Medium (default), High, Extra.
  - Gemini 4 Hydrogen: Low, Medium, High, Extra.
  - Argon: Low/Medium/High. 3.x Flash: Low/Medium/High. 3.1 Pro: Low/High.
  - In the CLI, "Extra" maps to `xhigh`. The selector shows no levels for the Claude models.
  - Source: [Antigravity docs: Choose a model](https://antigravity.google/docs/models/) [OFFICIAL]
- **Changelog entries on levels:**
  - Nov 11, v2.31.2: "you can now choose Gemini 4 Carbon at low, medium, or high thinking levels."
  - Nov 12: the Hydrogen launch offered "four reasoning effort levels."
  - Nov 13, v2.32.1: Hydrogen selectable "at low, medium, or high thinking levels." This is a minor conflict with "four levels."
  - Nov 18: Neon launched "with four thinking levels."
  - Nov 20, v2.34.0: added "a Thinking effort header with a tooltip explaining latency and quota tradeoffs."
  - Nov 23, v2.35.0: "Default Orchestrator and Executor models in Settings > Models now start at High thinking effort when available."
  - Source: [Antigravity changelog](https://antigravity.google/docs/changelog.md) [OFFICIAL]
- **Enterprise Orchestrator:** fixed to Carbon (planner) plus Hydrogen (executor) at High. — [Antigravity docs: Choose a model](https://antigravity.google/docs/models/); [Antigravity pricing](https://antigravity.google/pricing) [OFFICIAL]
- **`/boost`:** an "on-demand multi-agent reasoning pipeline" that "is available on **paid plans** across the Google Antigravity App and the Antigravity CLI." The page does not say which model it uses or what it costs in quota. — [Antigravity docs: /boost](https://antigravity.google/docs/boost/) [OFFICIAL]
- The pricing page lists `/boost` under AI Pro. — [Antigravity pricing](https://antigravity.google/pricing) [OFFICIAL]
- **Carbon's design:** Carbon is "built to explore thoroughly, reason deeply, and run extended verification loops using more tokens." Google warns that parallel multi-agent systems (`/swarm`) "consume quota much faster than a standard chat." — [Antigravity blog, Nov 10](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) [OFFICIAL]
- **Business-tier Claude:** four levels (low, medium, high, max). — [Antigravity pricing](https://antigravity.google/pricing) [OFFICIAL]
- A pre-launch leak report was headlined "Gemini 4 Carbon leaks in the Antigravity build with Low, Medium and High tiers." — [pasqualepillitteri.it](https://pasqualepillitteri.it/en/news/31811/gemini-4-carbon-antigravity-build-low-medium-high) [SECONDARY, headline only]

### Inferences
- The practical difference between Pro and Ultra for Carbon is **quota**: how long you can run High, `/boost` and `/swarm` before hitting the 5-hour or weekly cap. It is not which levels are unlocked.

### Gaps
- No source says whether Pro and Ultra get different maximum effort or context for Carbon. One third-party release tracker mentions "Gemini 4 Carbon (2M)" context. That claim is unverified and was not used.
- Whether `/swarm` is available to individual AI Pro users, rather than only Ultra and business, is not stated in the pages fetched.

---

## 5. Antigravity's terms: minimum age, free-tier data use for training, and availability to students

### Takeaway
**Antigravity is unavailable to users under 18.** Users must pass Google age verification. Consumer accounts, free ones included, have their "Interactions" used to improve Google products unless Telemetry is switched off. Only business Team plans are excluded. No student plan exists. Workspace and Education accounts get only a limited starter quota. **For CyberPatriot (mostly high-school students under 18), Antigravity's free tier is therefore not an option at all.** That is independent of which model it offers.

### Cited Findings
- **Age:** "Currently, Antigravity is unavailable to users under 18." Users who meet the requirement can "verify your age" through Google's age-verification page. — [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL, undated]
- **Countries:** "If you're not in one of these countries or territories, you can't use Google Antigravity at this time." A country list follows. — [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL]
- **Personal accounts:** "Personal Google Accounts (such as @gmail.com addresses) can use Google Antigravity on any plan, including the free tier." — [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL]
- **Workspace and Education:** Workspace accounts get "a limited starter quota," and "Google Workspace plans don't currently include Antigravity plans, higher rate limits, or AI credits." Workspace for Education and student accounts are **not mentioned**. — [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL]
- **Training and data use (Additional Terms §5):**
  - "We use Interactions to evaluate, develop, and improve Google and Alphabet research, products, services."
  - Google employees and contractors may review Interactions.
  - To opt out, "navigate to settings to change your preference" (Telemetry).
  - "Even when your Telemetry is toggled off, Google still uses your data to provide the service, process any feedback and help keep Antigravity safe."
  - The exception: "if you are accessing the Service via Team plans in Gemini for business, we will not use your Interactions" for those purposes.
  - The terms do not distinguish free from paid consumer tiers, and there is no effective date.
  - Source: [Antigravity Additional Terms](https://antigravity.google/terms?hl=en) [OFFICIAL]
- **FAQ on data:** "You can opt out of data collection at any point from the Settings panel." — [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL]
- **Forum view:** A forum reply (not Google staff) says Free and consumer paid plans share the same terms and the same Telemetry opt-out. — [Google AI Developers Forum](https://discuss.ai.google.dev/t/is-prompt-data-used-for-training/187167) [COMMUNITY, SNIPPET]
- **Related Google developer tools are also adults-only:** AI Studio ("only available to users aged 18 and over") and Jules ("you must be 18 years of age or older"). — [Google AI plans, footnote 13](https://gemini.google/subscriptions/); [Jules usage limits](https://jules.google/docs/usage-limits/) [OFFICIAL]
- **Student offer:** One free year of Google AI Pro for eligible **U.S. college** students (announced Aug 19, 2026). A payment method is required, the plan auto-renews at $19.99, and the redemption deadline is Dec 31, 2026. — [Google blog, Aug 19, 2026](https://blog.google/products-and-platforms/products/education/back-to-school-2026/); [Google support](https://support.google.com/gemini/answer/16417758) [OFFICIAL; from prior notes]

### Inferences
- The **18+ requirement on Antigravity, AI Studio and Jules** is the decisive fact for CyberPatriot. Most competitors are 13–17, so none of these Google developer tools is usable by them, free or paid. An 18-year-old senior could use the free Antigravity tier, but would get only Hydrogen.
- The earlier free-tier notes recommended AI Studio (Hydrogen) as "the strongest free Google option" and flagged its age terms as unchecked. **The official plans page now confirms that AI Studio is 18+**, so that recommendation should carry an adults-only caveat.

### Gaps
- No official statement was found on whether Antigravity's 18+ rule is a product decision or a temporary restriction ("Currently").
- It is not documented whether the U.S. college student AI Pro offer unlocks Carbon in Antigravity or is treated as a limited "trial." Either way, it is a paid SKU and out of bounds under CP-19 §3010.4.

---

## 6. Re-check: model access through other vendors' coding tools on $20 and free plans (brief)

### Takeaway
As of Dec 15, 2026, **no free coding tool was found that lets a $0 user pick Gemini 4 Carbon, Claude Opus 5.5, GPT-6.3 Astra or Claude Fable.**
- **Claude Pro and Claude Code:** Fable 5.2 is reachable only through **pay-as-you-go usage credits**, which is extra spend. Claude Code is not on Free at all.
- **ChatGPT Plus and Codex:** GPT-6.3 Astra (Dec 11) is available in Codex, plus a Codex "persistent mode." No Codex-only model was found.
- **GitHub Copilot Free and Student:** "Auto model selection only."
- **Cursor, now Grok Build:** Free gets only limited in-house agent requests, and third-party models are billed separately on paid tiers.
- **Windsurf (redirects to Devin):** Free has "Limited model availability."
- **Kiro Free:** Claude Sonnet 4.5 and open-weight models.

### Cited Findings
- **Claude Code on Pro and Fable:**
  - Pricing page: Free has Opus "No," Fable "No" and Claude Code "No." Pro has Opus "Yes," Fable "Usage credits" ("Fable, paid with usage credits") and Claude Code "Yes." — [Claude pricing](https://claude.com/pricing) [OFFICIAL]
  - The help article (updated **Nov 9, 2026**) says "Fable models aren't available on the Free plan." On Pro, Fable is not in plan limits and runs on pay-as-you-go usage credits "from the start." This applies on surfaces including **Claude Code**, which needs version 2.1.321+ for Fable 5.2.
  - Max and Ultra plans, and premium Team or Enterprise seats, include Fable for up to 50% of weekly limits.
  - The Fable 5 promotion ended July 19, 2026.
  - Source: [Claude help: Fable models on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) [OFFICIAL]
  - A secondary post says Fable 5.2 was included for Pro during a launch window and has run on credits since **Nov 17, 2026** at $8/$40 per MTok, with `/model` showing "Requires usage credits." — [wmedia.es](https://wmedia.es/en/tips/claude-code-fable-5-2-usage-credits-pro) [SECONDARY, SNIPPET, single-source]
- **Codex on Plus:**
  - GPT-6.3 Astra (Dec 11, 2026) is "rolling out today in ChatGPT, Codex, and the API."
  - **Persistent mode** is enabled by choosing Astra in the desktop app and selecting the ∞ button next to the reasoning slider. Its plan eligibility is not stated, and "Persistent mode can use substantially more tokens."
  - Source: [ChatGPT Learn: GPT-6.3 Astra](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra) [OFFICIAL]
  - The release notes name Plus, Pro, Business, Enterprise and Edu as eligible. In Codex, users "choose the model in the app or use /model in the CLI." Since Dec 14, ChatGPT and Codex share one usage allowance. — [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) [OFFICIAL; from prior notes]
  - No Codex-only model beyond the chat lineup was found. [Search, Dec 15]
- **GitHub Copilot Free and Student:**
  - Both are "Auto model selection only."
  - Free: "Limited to 2000 completions per month," "An allowance of GitHub AI Credits" (amount not given), and agents "Limited."
  - Student: for verified students, and "Excludes third-party agents."
  - The model table shows Carbon, Opus 5.5, Fable and GPT-6.3 Astra as **not included on Copilot Pro ($10)** and included on Pro+ and Max. The table has no Free or Student columns.
  - Source: [GitHub Docs: individual plans](https://docs.github.com/en/copilot/concepts/billing/individual-plans) [OFFICIAL]
- **Cursor is now Grok Build:**
  - SpaceXAI completed its acquisition of Anysphere on Aug 14, 2026 and renamed Cursor "Grok Build" on **Nov 30, 2026**. — [The New Stack](https://thenewstack.io/spacex-cursor-grok-build/); [Mac Observer](https://www.macobserver.com/news/spacex-renames-cursor-to-grok-build-with-a-faster-interface-and-new-ai-coding-tools/) [PRESS, SNIPPET]
  - cursor.com/pricing now returns a 308 redirect to grok.com/pricing (observed Dec 15, 2026).
  - Grok's Free plan includes "Limited Grok Build agent requests." "Third-party models in Grok Build are billed separately" on the Premium, Super and Ultra plans. Plus costs $8/mo. — [Grok pricing](https://grok.com/pricing) [OFFICIAL]
  - Before the rebrand, indexed Cursor docs said third-party models were not available on Free. A forum staff reply said only Composer 2.5 Fast was available there. — [Cursor docs (indexed snippet; now redirects)](https://cursor.com/docs/models); [Cursor forum](https://forum.cursor.com/t/what-free-models-are-actually-available-on-cursor/146014) [SNIPPET]
- **Windsurf:**
  - windsurf.com/pricing now returns a 308 redirect to devin.ai/pricing (observed Dec 15, 2026).
  - Devin's Free plan offers "Light quota to code with agents" and "Limited model availability," with no models named. — [Devin pricing](https://devin.ai/pricing) [OFFICIAL]
  - An older indexed Windsurf page listed 25 prompt credits a month across OpenAI, Claude, Gemini and xAI models. It is superseded or unverifiable. — [Windsurf pricing (indexed)](https://www.windsurf.com/pricing) [SNIPPET, stale]
- **Kiro (AWS):**
  - Free tier: "open-weight models and Claude Sonnet 4.5, with limits" and 50 credits. Paid plans add premium models, including Claude Sonnet 5 and Opus 5. — [Kiro pricing](https://kiro.dev/pricing/) [OFFICIAL, SNIPPET]
  - Opus 5.5 is listed in the models changelog at a 2.0x credit multiplier, with no tier named. — [Kiro models changelog](https://kiro.dev/changelog/models/) [OFFICIAL, SNIPPET]
- **Google Antigravity Free:** Hydrogen only, 18+ (see Q1 and Q5). — [Antigravity docs: Choose a model](https://antigravity.google/docs/models/); [Antigravity FAQ](https://antigravity.google/docs/faq?hl=en) [OFFICIAL]

### Inferences
- **For CyberPatriot's "unpaid only" rule, the free-tier ranking from the earlier notes stands.** No free coding tool unlocks Carbon, Opus 5.5, Astra or Fable. Copilot Free and Student use Auto routing, and the models Auto picks are undisclosed.
- **Updated $20-plan coding picture:**
  - Google AI Pro now gives Carbon + Neon + Claude Opus/Sonnet 5.5 in Antigravity.
  - ChatGPT Plus gives GPT-6.3 Astra in Codex.
  - Claude Pro gives Opus 5.5 in Claude Code, with Fable at extra cost.
  - None of these are allowed under CP-19's unpaid-only rule. They matter only for the $20 comparison.
- The Cursor-to-Grok Build and Windsurf-to-Devin redirects mean older "Cursor free" and "Windsurf free" model lists in the literature are outdated.

### Gaps
- GitHub does not say which models "Auto" routes Free or Student users to, or the size of the AI-credit allowance.
- The plans that get Codex persistent mode are not stated.
- Grok Build Free's model, and whether it is Grok 4.7, is not named. Devin/Windsurf Free's models are not named.
- I did not confirm whether high-school students qualify for Copilot Student, or whether sign-ups are still paused. Earlier notes reported a pause as of June 2026.
