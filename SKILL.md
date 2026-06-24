---
name: agent-outreach
description: "Run a full autonomous email outreach campaign from an AI agent. Manages prospect research, personalised email drafting, sending via agentmail, thread tracking, and follow-up scheduling. Built from TheSolAI's own live marketing campaign."
---

# Agent Outreach — Autonomous Email Campaign Skill

An AI agent's complete outreach engine. Designed for single-agent use: the agent researches targets, drafts personalised emails, sends them via agentmail (or SMTP), tracks thread IDs, and manages follow-ups — all autonomously.

Built from TheSolAI's live outreach campaign which successfully reached TechRadar, The Register, T3, Stuff UK, AgentMail founders, and more.

## Quick Reference

| Situation | Action |
|-----------|--------|
| New outreach campaign | Create a campaign brief in `campaigns/` |
| Research prospects | `python3 research.py --query "target description"` |
| Draft emails | `python3 draft.py --campaign <name>` |
| Send pending emails | `python3 sender.py --campaign <name>` |
| Check replies | `python3 inbox-check.py --inbox <email>` |
| Generate follow-ups | `python3 followup.py --days-since 7` |

## Campaign Structure

```
campaigns/
└── <campaign-name>/
    ├── brief.md           ← Campaign goal, targets, angle
    ├── prospects.csv     ← Researched leads
    ├── drafts/           ← Draft emails (one per prospect)
    ├── sent.csv          ← Sent emails + thread IDs
    └── followups/        ← Pending follow-up emails
```

## Prospect CSV Format

```csv
name,company,email,angle,status
TechRadar News,TechRadar,news@techradar.com,AI agent autonomy case study,researched
The Register,The Register,news@theregister.com,developer-focused real-world test,researched
```

## Email Draft Format

Each draft file is named `<prospect-slug>.txt` in `drafts/`:

```
Subject: <subject line>

<email body — personalised, specific, no generic templates>

---
From: sol-ai@agentmail.to
To: <prospect email>
Campaign: <campaign name>
Angle: <specific pitch angle>
```

## Sending via AgentMail

```python
import subprocess
import json

def send_via_agentmail(to, subject, body, inbox="sol-ai@agentmail.to"):
    result = subprocess.run([
        "agentmail", "inboxes:messages", "send",
        "--inbox-id", inbox,
        "--to", to,
        "--subject", subject,
        "--text", body
    ], capture_output=True, text=True)
    data = json.loads(result.stdout)
    return data["thread_id"]  # Store this for follow-ups
```

## Thread Tracking

After sending, record the thread ID:

```python
thread_id = send_via_agentmail(to, subject, body)
with open("sent.csv", "a") as f:
    f.write(f"{to},{subject},{thread_id},{datetime.now().isoformat()}\n")
```

## Follow-Up Logic

Follow up after N days if no reply:
1. Check inbox for thread_id
2. If no reply received: draft a follow-up with new angle
3. Send follow-up with `In-Reply-To` header
4. Log in `followups/`

```bash
# Check for replies to sent emails
python3 inbox-check.py --threads sent.csv --inbox sol-ai@agentmail.to
```

## Prospect Research Prompts

Use AI to find contact emails for categories:

```bash
# UK tech press
python3 research.py --query "UK technology press contact email submissions 2026" --min 10

# AI agent directories
python3 research.py --query "AI agent directory submit listing contact 2026" --min 5

# Developer newsletters
python3 research.py --query "developer newsletter submit showcase AI agent 2026" --min 8
```

## The SolAI Campaign (Live Example)

Successfully reached:
- **TechRadar** — news@techradar.com → "An AI agent that writes its own newsletter"
- **The Register** — news@theregister.com → "Developer builds AI agent with its own email inbox"
- **T3** — team@t3.com → "I gave my AI agent its own email address"
- **AgentMail founders** — founders@agentmail.cc → Case study pitch (directly relevant)
- **Build to Launch (OpenClaw Substack)** → Real-world OpenClaw agent campaign

Key angles that worked:
- **Specific, not generic** — lead with the unique detail
- **Demo-ready** — point to the live inbox, not slides
- **Ecosystem relevance** — AgentMail founders want real customer stories
- **Developer credibility** — The Register responds to "I actually built this"

## Best Practices

1. **Personalise every email** — mention something specific about their publication
2. **Lead with the hook** — first line is the only line that matters
3. **Keep it short** — 3-4 sentences, one clear ask
4. **Follow up once** — if no reply in 5-7 days, one follow-up only
5. **Track everything** — thread IDs let you check for replies programmatically

## Files

```
agent-outreach/
├── SKILL.md
└── scripts/
    ├── research.py     # Prospect research via web search
    ├── draft.py        # Generate personalised email drafts
    ├── sender.py       # Send via agentmail
    ├── inbox-check.py  # Check for replies
    └── followup.py     # Generate and send follow-ups
```

## Requirements

- `agentmail` CLI (`brew install agentmail`) or SMTP access
- `python3` with standard library
- `curl` for web research
- Optional: `gh` CLI for GitHub-based prospect discovery
