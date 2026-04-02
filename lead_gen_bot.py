#!/usr/bin/env python3
"""Lead Gen Bot - Generates lead profiles and personalized outreach messages using OpenRouter.

This script connects to OpenRouter's API to generate 10 realistic lead profiles
across various industries, each paired with a personalized outreach message
designed to start a conversation.
"""

import json
import sys

import requests

OPENROUTER_API_KEY = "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"
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "qwen/qwen3.6-plus:free"

SYSTEM_PROMPT = """You are a lead generation expert. Generate a JSON array of exactly 10 lead profiles.

Each lead profile must have these fields:
- name: full name of the contact
- title: their job title
- company: company name
- industry: industry sector (e.g., SaaS, E-commerce, Healthcare, FinTech, etc.)
- pain_points: array of 2-3 likely pain points for this person
- outreach_message: a personalized, concise outreach message (2-4 sentences) that references their role/company and offers to help with automation/AI solutions. Be genuine and conversational, not spammy.

Make each lead unique with different industries and realistic details.
Return ONLY valid JSON - no markdown fences, no preamble, no trailing text."""

USER_PROMPT = """Generate 10 diverse lead profiles across different industries. Include a mix of startups, mid-market, and enterprise companies. Make the names, companies, and industries realistic. Return the response as a pure JSON array."""


def generate_leads() -> list:
    """Generate lead profiles using OpenRouter."""
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://ztagency.com",
        "X-Title": "Lead Gen Bot",
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": USER_PROMPT},
        ],
        "temperature": 0.7,
        "max_tokens": 4096,
    }

    response = requests.post(OPENROUTER_API_URL, headers=headers, json=payload, timeout=120)
    response.raise_for_status()

    data = response.json()
    content = data["choices"][0]["message"]["content"].strip()

    # Strip markdown fences if the model adds them
    if content.startswith("```"):
        content = content.split("\n", 1)[1]
    if content.endswith("```"):
        content = content.rsplit("\n", 1)[0]

    leads = json.loads(content)
    return leads


def display_leads(leads: list) -> None:
    """Pretty-print the generated leads."""
    print("=" * 70)
    print("  LEAD GENERATION RESULTS")
    print("=" * 70)
    print(f"\n  Generated {len(leads)} lead profiles\n")

    for i, lead in enumerate(leads, 1):
        print(f"  --- Lead #{i} ---")
        print(f"  Name:     {lead.get('name', 'N/A')}")
        print(f"  Title:    {lead.get('title', 'N/A')}")
        print(f"  Company:  {lead.get('company', 'N/A')}")
        print(f"  Industry: {lead.get('industry', 'N/A')}")
        pain = lead.get("pain_points", [])
        if pain:
            print("  Pain Points:")
            for p in pain:
                print(f"    - {p}")
        print("  Outreach:")
        print(f"    {lead.get('outreach_message', 'N/A')}")
        print()

    print("=" * 70)


def save_leads(leads: list, filepath: str) -> None:
    """Save leads to a JSON file."""
    with open(filepath, "w") as f:
        json.dump(leads, f, indent=2)
    print(f"\nLeads saved to {filepath}")


def main() -> None:
    """Main entry point."""
    print("\nConnecting to OpenRouter to generate leads...")
    print(f"Model: {MODEL}\n")

    try:
        leads = generate_leads()
    except Exception as e:
        print(f"Error generating leads: {e}", file=sys.stderr)
        sys.exit(1)

    display_leads(leads)

    output_file = "leads_output.json"
    save_leads(leads, output_file)

    print("\nDone!")


if __name__ == "__main__":
    main()
