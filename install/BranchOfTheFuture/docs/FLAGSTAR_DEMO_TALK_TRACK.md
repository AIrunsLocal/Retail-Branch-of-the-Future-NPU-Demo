# Flagstar — "Branch of the Future" Demo Talk Track

**Audience:** Flagstar Bank stakeholders — retail banking leaders, branch operations, IT / CISO / compliance
**Presenter:** Robert
**Event:** Flagstar onsite — July 8, 2026
**Device:** Surface Copilot+ PC · Intel Core Ultra 7 268V (Lunar Lake) · **Phi‑4 Mini on the NPU** via Microsoft Foundry Local
**App URL:** http://localhost:5004  ·  Brand: **Flagstar Bank** (navy + orange)

> **The whole demo in one sentence:** *A Flagstar advisor's workstation where every AI action — prep, identity, live coaching, compliance, meeting notes — runs on the device's NPU, so customer data never leaves the branch.*

---

## The Line That Wins the Room

> **"You're finally seeing what AI can do besides chat."**

Everyone at Flagstar has typed into a chatbot. This is different: an **agent** that chains calendar + CRM + a 27‑product catalog + cross‑sell + synthesis into real work — and does it **inside Flagstar's data sphere**. If you land nothing else, land this: *this isn't a chatbot with a bank skin — it's a workflow engine that happens to use AI, and it runs where the data already lives.*

**The arc:** Capability → Personal Value → Trust. Show it can *act*, make it *personal* to a Flagstar advisor and customer, then *prove* nothing left the device.

---

## Pre‑Flight Checklist (do this 10 minutes before)

- [ ] **App is up on the right port:** browser open to **http://localhost:5004** (5000–5003 are often taken by other apps on this machine).
- [ ] **Brand is Flagstar:** navy sidebar, orange accents, "Flagstar Bank" in the header, customer **Jackie Rodriguez**. If it looks like Zava, run `switch-brand.cmd flagstar` and restart.
- [ ] **Model is on the NPU:** the launch log shows `phi-4-mini-instruct-openvino-npu` and `Backend: NPU (optimal)`. (If it shows GPU/`qwen`, another app grabbed the shared Foundry model — restart the app so it re‑selects phi‑4‑mini on the NPU.)
- [ ] **Foundry Local is running** and `/health` returns `ready: true` (visit http://localhost:5004/health).
- [ ] **Warm it up:** run **Prep Next Client** and **Brief Me** once now so the first live click is instant (first inference after load is ~10–15s; after that it's fast).
- [ ] **NOT running as Administrator** (elevation breaks Foundry's named‑pipe IPC and stalls calls).
- [ ] **Close other local‑AI apps** if the NPU feels contended.
- [ ] **Airplane‑mode ready:** know where the **Go Offline** toggle is (sidebar footer). Optionally pre‑stage real Airplane Mode for the finale.
- [ ] **Have the preset images ready** (Jackie's license, Jackie's check, McLovin) — cameras can be flaky in airplane mode, presets always work.

**One‑command relaunch (if needed):**
```powershell
$env:NPU_PORT=5004; $env:PYTHONUTF8=1
cd "install\BranchOfTheFuture"; python npu_demo_flask.py --demo-mode --port 5004
```

---

## Setting the Stage (30 seconds)

> "What you're looking at is a Surface Copilot+ PC running a local AI model — **Phi‑4 Mini through Microsoft Foundry Local**, entirely on the NPU in this device. No cloud, no API calls, no customer data leaving the laptop.
>
> The app is **Branch of the Future** — a working prototype of what a Flagstar advisor's workstation looks like when you bring AI to the edge, **inside the customer's data sphere**, where Microsoft's trust framework keeps it. Everything you see today is Flagstar‑branded and runs the same on any Copilot+ PC in any branch."

**Why it resonates:** "data sphere" implies a *boundary*, not just a policy. Foundry Local is a **Microsoft** runtime, the model is **Microsoft‑approved**, the device is **Surface** — no third‑party bolt‑on. *That's why you trust Microsoft.*

---

## Demo 1 — Prep Next Client · **Advisor Assistant** tab (`chat`)

**Click:** Advisor Assistant → the **Prep Next Client** chip (or type "Prep Next Client").

> **Value in one line:** Calendar + Dynamics 365 + a 27‑product catalog + cross‑sell, six operations in ~10 seconds, all on‑device.

### Talk track
> "Alan, a Flagstar relationship manager, sits down before his next appointment and says **'Prep Next Client.'** Watch what the AI does on this device in about ten seconds.
>
> First it reads Alan's **live Outlook calendar** — Work IQ, via Microsoft Graph — and finds the actual client meeting, skipping the huddle, training, and lunch.
>
> Then it makes an **MCP call into Dynamics 365** — Microsoft's Model Context Protocol, a secure way for the agent to talk to Flagstar's CRM — and pulls back **Jackie Rodriguez's** full profile: contact, accounts, recent activity.
>
> Here's the interesting part: it scans Flagstar's **product catalog — 27 products** across deposits, lending, investments, insurance — and compares what Jackie *has* to what she *doesn't*, checking **13 cross‑sell triggers**. Checking but no savings? Kids but no 529? An old 401(k) at a previous employer? Each gap comes with a **talk track Alan can use word‑for‑word**, plus a relationship tier — New, Growth, Established, Private.
>
> All of that happened locally. Jackie's balances, product gaps, financial profile — none of it left this device. For a bank, that isn't a nice‑to‑have. **Data is king here.**"

### Point out on screen
- The product recommendations **with ready‑to‑use talk tracks** (scroll the response)
- Product‑gap count and **penetration tier**
- **Inference time** in the response footer
- "Work IQ" (Graph) and "MCP" (D365) — Microsoft platform capabilities, said naturally

### Optional "AI that acts, under control" mini‑beat
If the room wants proof it can *do* things, not just talk:
1. Click **Meeting Agenda** → the agent **writes a file to disk** ("not suggested text — a file").
2. Click **Review & Summarize** → it **pauses on an approval card** ("it tells me what it wants to access, and waits").
3. Click **Approve** → it reads and summarizes. Then **AI Action Log** → a timestamped **trust receipt** of every action. *"That's what compliance‑ready AI looks like."*

---

## Demo 2 — Morning Briefing · **Morning Briefing** tab (`day`)

**Click:** Morning Briefing → **Brief Me**. (Cards at the top show live counts of **emails / events / tasks**.)

> **Value in one line:** The same NPU engine becomes Alan's chief of staff — reads his inbox, calendar, and tasks, and hands back an executive briefing.

### Talk track
> "Same AI engine, different job — now it's Alan's chief of staff. Peek at the **calendar card**: today's Flagstar schedule, standard `.ics` — the same format Outlook exports.
>
> Click **Brief Me.** While it works, watch the streaming progress — it's reading the inbox, the calendar, the task list, and cross‑referencing them. *(≈45s — narrate through it.)*
>
> The briefing names the people Alan will see today, connects an email to an action item, and flags what matters — including **Jackie's 529 question** that came in overnight, tied to her appointment. My calendar, my email, my tasks, connected by AI in seconds — and **none of it left the device.**"

### Presenter tip
The Brief Me generation takes ~45s. The streaming messages ("Reading calendar… Scanning inbox…") are your talking points — **don't talk over the result once it lands; let them read their world reflected back.** If timing is tight, pre‑run it during setup and show the cached result, then re‑run live if you have time.

---

## Demo 3 — PII Guard / Auditor · **PII Guard** tab (`auditor`)  ⭐ the compliance beat

**Click:** PII Guard → **Contract / Legal Review** → **Analyze Demo NDA**. Then show **Marketing / Campaign Review** → **Review: Risky Campaign Brief**.

> **Value in one line:** On‑device risk analysis with **PII redaction before anything ever escalates** — compliance by architecture, not by policy.

### Talk track
> "This is the one that lands with your compliance team. The AI reads an **NDA** locally and produces a structured risk analysis — it flags the high‑risk clauses (an aggressive non‑compete, one‑sided liability) and recommends whether to escalate.
>
> Here's the architecture that matters: **before** anything could ever go to a larger cloud model for a second opinion, the app runs an on‑device **PII scan and redaction** — SSNs, account numbers, names, become `[REDACTED]`. The sensitive bytes never leave. You get frontier‑model quality on the hard cases **without** sending client PII to the cloud.
>
> Same pattern for a **marketing/campaign review** — it checks claims against compliance rules and gives a clear verdict, documents first. Every review happens inside Flagstar's data sphere."

### Point out on screen
- The structured **risk card** and escalation recommendation
- The **redaction step** — `[REDACTED SSN]`, `[REDACTED Account]` — *"this is what leaves the device: nothing sensitive."*
- **"Compliance by architecture, not by policy"** — the single most resonant line with bank CXOs

*(Also available: run the PII scanner over the sample loan application to show SSN/account detection on a real form.)*

---

## Demo 4 — ID & Check Verify · **ID & Check Verify** tab (`id`)

**Click:** ID & Check Verify → **Demo Preset: Driver's License (Jackie)** → **Verify**. Then the **check deposit** preset. Optional: the **McLovin** fraud preset.

> **Value in one line:** Camera → OCR → AI validation → D365, in seconds, with **zero PII egress**.

### Talk track
> "New account opening starts with identity. Alan points the camera at Jackie's driver's license. The AI runs **OCR and document analysis right on the NPU** — name, address, DOB, license number, expiration, state, class: seven structured fields from an image.
>
> Then it *reasons* about them — expired? consistent? red flags? Here: **Valid. Jackie Rodriguez, Michigan license, current.** The verified identity flows into an **MCP call to Dynamics 365** to match or create her record — camera to CRM, no retyping.
>
> Now a **check deposit** — same idea: the AI reads the check, extracts the amount and details on‑device, and logs it to Jackie's timeline in D365. The license photo, the DOB, the check image — **none of it went to a cloud endpoint.** That's compliance by architecture."

### Fun fraud moment (optional)
> "Try the **McLovin** preset — the AI catches the expired date, the single name, the address mismatch. It's not just reading fields, it's **reasoning** about them."

---

## Demo 5 — Live Assist · **Live Assist** tab (`live`)

**Click:** Live Assist → **Start Demo Script** (or the live mic if you're comfortable). Watch the right‑hand insight panel.

> **Value in one line:** A real‑time conversation copilot — sentiment + specific, actionable guidance — with the **audio never leaving the device**.

### Talk track
> "Alan is now in a live conversation with Jackie. Watch the right side of the screen as the AI does three things at once:
>
> **Sentiment** — when Jackie mentions the **fees at her last bank**, the AI catches the shift.
>
> **Actionable insights** — not generic advice. She asks **Roth vs. traditional IRA**; the AI surfaces the specifics. She mentions her kids; it surfaces the **2026 529 contribution limit ($18,000/beneficiary)**. She mentions an old 401(k); it flags the **Roth conversion** opportunity. Right numbers, right moment.
>
> **Cross‑sell signals** — it recognizes product openings as they come up naturally, so Alan can make the right recommendation with confidence.
>
> The architecture point: in a cloud conversation‑intelligence product you're **streaming customer audio** — financial details, account numbers — to a third‑party API. Here, speech‑to‑text **and** analysis run on the NPU. **A human conversation, enriched by AI, zero data egress.** The same pattern applies to healthcare, insurance, and any regulated conversation."

---

## Demo 6 — Meeting Notes · **Meeting Notes** tab (`field`)

**Click:** Voice Capture → Camera / Classify → Generate Report → **Post to D365** → (optional) **Translate**.

> **Value in one line:** Five AI calls across two models and two backend services → one CRM‑ready deliverable, **zero bytes transmitted**.

### Talk track
> "This is where it all comes together into a post‑meeting workflow.
>
> **Voice Capture** — Alan speaks his notes; the AI extracts client, date, products discussed, referral source from unstructured speech. *(AI call #1.)*
>
> **Document Classification** — he snapped a photo of Jackie's retirement statement. A **second** model — **Phi Silica Vision** on the same NPU — classifies it (e.g., a 403(b)/retirement statement) with a confidence score and plain‑English reason. Two local models, one workflow.
>
> **Report Generation** — the AI writes a **Client Meeting Summary**: recap, client action items, Alan's follow‑ups, a draft follow‑up email, and D365 task entries.
>
> **Post to D365** — one click and it flows into Jackie's timeline via MCP. No 20 minutes of data entry.
>
> **Translate** — for multilingual communities, one click renders the report in Spanish, still on‑device.
>
> Count it up: **five AI calls, two models, two backends, one CRM‑ready deliverable — zero bytes of customer data transmitted.** That's AI at the edge in production."

---

## The Airplane‑Mode Moment (20 seconds) — the proof

**Click:** **Go Offline** in the sidebar footer (or flip real Airplane Mode).

> "Let me remove any doubt. I'm turning off the network." *(toggle)* "Now I'll re‑run one of these." *(re‑run Prep Next Client or classify an ID)* "**No network. Still works — because it never needed the network.** Copilot+ PCs aren't just better laptops; they're the only place this class of AI can safely run."

Stop. Let them talk.

---

## Optional — Governance / Agent 365 (for a CISO / IT audience)

> **Note:** The Agent 365 governance pane (IT‑Admin persona, agent registry, Shadow‑AI alert, tokenomics) is **not enabled in this Flagstar build** — the active personas are **Alan (Relationship Manager)** and **Frank (Branch Manager)**. If IT/CISO leadership will be in the room and you want the "how do you *govern* it?" story (green = local NPU, blue = Copilot, red = Shadow AI, one‑click block), ask Neil to enable the IT‑Admin persona + governance tab before the session — it's a strong closer for compliance buyers.

Even without the pane, weave the governance message in verbally: *"Every one of these actions has an identity, scoped permissions, and an audit trail — governed the same way Entra governs your users and apps today."*

---

## Closing — Tokenomics & Carbonomics

**Point at:** the session‑stats widget in the sidebar. *(Optional: Ctrl+Shift+M for the live CPU/GPU/NPU overlay.)*

> "The business case. Everything we just did — prep brief, ID, live insights, meeting report — ran locally. At cloud LLM enterprise pricing you'd pay per million tokens; here the token cost is **zero**. The hardware is the investment; **the inference is free forever** — no per‑token billing, no surprise invoices.
>
> And **carbonomics**: a cloud call burns energy in a data center; this NPU draws only a few watts and drops right back. Measurable grams of CO₂ avoided — material for ESG reporting at Flagstar's scale.
>
> Three things no cloud‑only solution can give you: **data sovereignty, zero marginal cost, and sustainability.** That's Branch of the Future. Local AI. Real workflows. **Data is king.**"

---

## Quick Reference — Demo Flow Cheat Sheet

| # | Tab | Click | Time | One‑line value |
|---|-----|-------|------|----------------|
| 0 | — | Set the stage | 30s | Foundry Local, Microsoft‑approved model, on‑device |
| 1 | Advisor Assistant | **Prep Next Client** | ~15s | Calendar + D365 + catalog + cross‑sell — 6 ops, on‑device |
| 2 | Morning Briefing | **Brief Me** | ~45s | Inbox + calendar + tasks → executive briefing |
| 3 | PII Guard | **Analyze Demo NDA** | ~20s | Risk analysis + **PII redaction before escalation** |
| 4 | ID & Check Verify | **Preset: Jackie DL → Verify** | ~5s | Camera → OCR → AI → D365, zero PII egress |
| 5 | Live Assist | **Start Demo Script** | ~90s | Real‑time sentiment + 529/Roth insights, audio stays local |
| 6 | Meeting Notes | Full workflow | ~60s | 5 AI calls, 2 models, 2 backends → CRM deliverable |
| ★ | — | **Go Offline** + re‑run | ~20s | Still works — proof it's local |
| 7 | Session Stats | Sidebar widget | ~30s | $0 tokens, CO₂ saved, NPU watts |

**Full demo:** ~20–25 min · **Hero demo:** pick one beat, go deep, ~5–7 min.

### 2‑minute version
1. **Prep Next Client** → 6 ops in 10s (30s)
2. **Brief Me** → narrate while it runs (50s)
3. **Go Offline** → re‑run, still works (20s)
4. **Session Stats** → $0 tokens (20s)

### Hero‑beat picks by audience
- **Retail / branch ops:** Prep Next Client + Live Assist (advisor productivity, cross‑sell)
- **Compliance / risk:** PII Guard (redaction before escalation) + the offline proof
- **IT / CISO:** ask to enable Governance; otherwise ID & Check + the "identity + audit trail" verbal framing

---

## Objection Handling

| They say | You say |
|----------|---------|
| "We already use cloud AI." | "Great for batch analytics. For **real‑time, PII‑heavy** work at the point of customer contact, local AI removes the compliance risk and the per‑query cost. They're complementary — this is the missing piece." |
| "Is the local model as good as GPT‑4?" | "For these domain workflows — extraction, classification, sentiment — a purpose‑built model on dedicated silicon matches or beats a general cloud model, and responds in seconds with zero network latency. And the hard cases escalate **after** redaction." |
| "Does it work offline?" | "Yes — everything except D365/Graph works in airplane mode, and those fall back gracefully to local data. I'll show you." |
| "What about model updates?" | "Foundry Local updates models through Windows Update — same channel as drivers. No retraining, no redeployment." |
| "What hardware?" | "Any Copilot+ PC with an NPU — Intel Core Ultra or Qualcomm Snapdragon X. Surface Laptop, Surface Pro, and a growing partner set." |
| "How do we govern it across the fleet?" | "Every agent gets an Entra identity, scoped permissions, and a full audit trail — governed like any user or app. We can show the Agent 365 governance view in a follow‑up." |
| "How did you build this?" | "One PM, an AI coding assistant, and a conversation — 'vibe coded.' If you can describe the workflow, AI can build the app. I can share the blog you can paste as a prompt." |

---

## Key Phrases to Weave In

- **"Data is king here."** — the anchor; punctuate every sovereignty point.
- **"That's why you trust Microsoft."** — after Foundry Local, MCP, or Graph.
- **"Inside the customer's data sphere."** — the exec‑friendly version of "on‑device."
- **"Compliance by architecture, not by policy."** — the line that lands hardest with bank CXOs.
- **"Work IQ"** (Graph) / **"MCP"** (D365) — Microsoft platform depth, said naturally.
- **"The hardware is the investment; the inference is free forever."** — the tokenomics closer.

---

## If Something Breaks Mid‑Demo

| Symptom | Fix |
|---------|-----|
| Page won't load on :5004 | Confirm the app is running; check http://localhost:5004/health. Relaunch with the pre‑flight command. |
| Wrong brand (looks like Zava) | `switch-brand.cmd flagstar`, then restart the app. |
| Responses slow / on GPU not NPU | Another app grabbed the shared Foundry model. Restart the app so it re‑selects `phi-4-mini` on the NPU (`Backend: NPU (optimal)`). |
| First answer takes ~15s | Normal cold inference — that's why we warm up in pre‑flight. Subsequent calls are fast. |
| Camera fails in airplane mode | Use the **preset images** (Jackie DL, Jackie check, McLovin). |
| Model call hangs | Don't run as Administrator. If Foundry dropped, `foundry service stop` then `start`, and relaunch. |

---

*Built on the proven arc from `docs/PARTNER_DEMO_TALK_TRACK.md`, tailored for the Flagstar retail‑banking onsite. Keep Flagstar branding; this material is customer‑specific — keep it in the private repo.*
