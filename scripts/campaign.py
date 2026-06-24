#!/usr/bin/env python3
"""
Agent Outreach — Campaign Manager
Tracks a full outreach campaign: prospects → drafts → sent → follow-ups
"""
import os, sys, json, subprocess, csv, argparse
from datetime import datetime, timedelta
from pathlib import Path

CAMPAIGNS_DIR = Path.home() / ".openclaw" / "campaigns"

def run(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip(), result.returncode

def status(campaign):
    camp_dir = CAMPAIGNS_DIR / campaign
    if not camp_dir.exists():
        print(f"❌ Campaign not found: {campaign}"); return

    prospects = camp_dir / "prospects.csv"
    drafts_dir = camp_dir / "drafts"
    sent = camp_dir / "sent.csv"

    print(f"\n📋 Campaign: {campaign}")
    print(f"   Directory: {camp_dir}")
    print(f"   Prospects: {prospects.exists() and sum(1 for _ in open(prospects))-1 or 0}")
    print(f"   Drafts:    {drafts_dir.exists() and len(list(drafts_dir.glob('*.txt'))) or 0}")
    if sent.exists():
        sent_count = sum(1 for _ in open(sent)) - 1
        print(f"   Sent:      {sent_count}")
        # Check pending followups
        age = datetime.now() - datetime.fromtimestamp(sent.stat().st_mtime)
        if age > timedelta(days=5):
            print(f"   ⚠️  Last sent {age.days} days ago — consider follow-ups")
    print()

def list_campaigns():
    print("\n📂 Campaigns:")
    if not CAMPAIGNS_DIR.exists():
        print("   No campaigns yet — create one with create-campaign")
        return
    for d in sorted(CAMPAIGNS_DIR.iterdir()):
        if d.is_dir():
            sent = d / "sent.csv"
            count = sum(1 for _ in open(sent)) - 1 if sent.exists() else 0
            print(f"   {d.name}: {count} sent")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Agent Outreach Campaign Manager")
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser("list", help="List all campaigns")
    p = sub.add_parser("status", help="Show campaign status")
    p.add_argument("campaign")
    sub.add_parser("create")
    p.add_argument("name")
    p.add_argument("--brief", default="")

    args = parser.parse_args()
    if args.cmd == "list": list_campaigns()
    elif args.cmd == "status": status(args.campaign)
    elif args.cmd == "create":
        d = CAMPAIGNS_DIR / args.name; d.mkdir(parents=True, exist_ok=True)
        (d / "drafts").mkdir(exist_ok=True)
        (d / "followups").mkdir(exist_ok=True)
        print(f"✅ Created: {d}")
    else:
        print("Commands: list | status <name> | create <name>")
