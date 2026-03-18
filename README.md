# Email Drafting Agent

An AI-powered CLI tool that reads an email you received and drafts a professional reply — with tone detection and context awareness.

## The Problem

Drafting email replies is one of the most time-consuming parts of a PM's day. You read a message, figure out the right tone, make sure you address every point, and rewrite it three times before hitting send. This agent does that thinking for you in seconds.

## How It Works

1. **Paste** the email you received
2. **Add context** (optional) — e.g. "decline politely" or "I'm free Thursday"
3. **Get a reply** — the agent analyzes tone and intent, then drafts a response you can copy and send

## Demo

```
$ python email_agent.py

==================================================
  📧 Email Drafting Agent
  Paste an email, get a ready-to-send reply.
==================================================

Paste the email you received (type 'done' on a new line when finished):

Hi Mohit,
Hope you're doing well. I wanted to check in about the Q2 roadmap review.
Can you send over the draft by Friday? Also, are we still aligned on
deprioritizing the notifications feature?
Thanks, Sarah
done

Any extra context? (press Enter to skip): I can send it by Thursday actually

⏳ Drafting your reply...

**Tone detected:** Professional, friendly
**Intent:** Requesting deliverable + confirming alignment

**Suggested reply:**

Hi Sarah,

Thanks for checking in! I'll have the Q2 roadmap draft over to you by
Thursday — a day ahead of schedule.

On notifications: yes, we're still aligned on deprioritizing it for Q2.
Happy to walk through the reasoning in our next sync if that's helpful.

Best,
Mohit
```

## Setup

```bash
# Clone the repo
git clone https://github.com/mohit3647/email-drafting-agent.git
cd email-drafting-agent

# Install dependencies
pip install -r requirements.txt

# Add your OpenAI API key
cp .env.example .env
# Edit .env and paste your key

# Run the agent
python email_agent.py
```

## Tech Stack

- **Python** — simple, single-file CLI
- **OpenAI GPT-4o** — tone analysis and reply generation
- **python-dotenv** — secure API key management

## Tradeoffs and Decisions

| Decision | Why |
|----------|-----|
| CLI over web app | Fastest path to a working tool. A web UI adds complexity without changing the core value |
| GPT-4o over GPT-3.5 | Better tone matching and nuance in professional emails — worth the extra cost |
| Single-file architecture | One script is easier to read, run, and maintain for a focused tool like this |
| Interactive loop | Users often draft multiple replies in one session — avoids restarting the script |

## What I Learned

- How to structure prompts that produce consistent, formatted output
- The importance of system prompts for controlling AI behavior vs. stuffing instructions into user messages
- That "extra context" as a feature dramatically improves reply quality with minimal code

## License

MIT
