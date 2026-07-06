# Flagstar Branch of the Future — Demo Flow (Frank, Branch Manager)

**App:** `http://localhost:5000`
**Launch:** `python npu_demo_flask.py --industry-pack flagstar`
**Backend:** NPU — `phi-4-mini-instruct-openvino-npu` (Backend: NPU optimal)
**Verified surfaces:** Kiosk, Customer Queue, Advisor Assistant (chat), Outlook calendar (live via Microsoft Graph)

---

## Setup (before you start)
- Confirm the app is running on the **NPU** (log shows `Backend: NPU (optimal)`).
- Kiosk pre-populated: **Jackie Rodriguez / (212) 888-0000 / "Check deposit assistance."**
- Queue pre-seeded with the day's customers.

---

## Demo Steps

1. **Open on the Kiosk** — Show the customer-facing check-in screen, pre-populated with
   **Jackie Rodriguez / (212) 888-0000 / "Check deposit assistance."** Talk to the
   self-service, on-device experience.

2. **ID Verification (on-device AI)** — Scan/submit Jackie's ID; the NPU analyzes it
   locally and extracts her details. Emphasize: **no data leaves the device** — private,
   fast, offline-capable.

3. **Customer joins the Queue** — Switch to the Branch Manager **Customer Queue**. Show it
   pre-seeded with the day's customers (Jackie 10:55, Sarah 10:59, Michael 11:04,
   Emily 11:09), each with tier, reason, and wait time. Point out the responsive one-line
   action buttons and check-in-time sorting.

4. **Select Frank in the sidebar** — Click Frank's bubble; the **Advisor Assistant** lights
   up beneath his profile, signaling his AI copilot is ready.

5. **Advisor Assistant — "Show me my calendar"** — Frank asks for his schedule. The
   assistant pulls his **live Outlook calendar** (7 clean events) via Microsoft Graph —
   Team Huddle, client meetings with Jackie & Sarah, compliance training, etc.

6. **Advisor Assistant — Prep for next client** — Ask it to prep Frank for his meeting with
   Jackie. It pulls her D365 profile, recent activity, and queue status into a briefing —
   all reasoning running **on the NPU**.

7. **Advisor Assistant — Banking Q&A** — Ask a free-text question (e.g., "What is a
   certificate of deposit?"). Shows the on-device LLM answering conversationally in ~3–5s,
   no cloud round-trip.

8. **D365 action** — Log the interaction / update the queue (check-in, reschedule, or
   complete Jackie's visit) to show the assistant writing back to Dynamics 365.

9. **Wrap** — Reinforce the theme: **AI-powered branch experience running entirely on the
   Copilot+ PC NPU** — private, fast, resilient, integrated with D365 + Outlook.

---

## Key talking points
- **Runs entirely on the NPU** — private, fast, works offline; no cloud inference.
- **Live integrations** — D365 (Dataverse) for customers/queue, Outlook (Microsoft Graph)
  for calendar.
- **Branch Manager copilot** — Advisor Assistant surfaces schedule, client prep, and
  banking answers in context.

## After a machine reboot (important)
The Foundry NPU model must be loaded in the Foundry service before the app can use the NPU:

```
foundry model load phi-4-mini-instruct-openvino-npu
```

Then launch the app. If the Advisor Assistant shows "Foundry is not available", verify the
cache location is `C:\Users\rohenr\.foundry\cache` (`foundry cache location`).
