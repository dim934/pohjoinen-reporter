"""
Pohjoinen Monthly Marketing Reporter
-------------------------------------
What this does:
  1. Takes structured marketing data (GA4, Google Ads, Meta, Klaviyo)
  2. Formats it into a prompt that gives Claude the full picture
  3. Claude writes the commentary section — the part Arttu currently spends
     2 days writing manually
  4. Prints a ready-to-paste monthly report

In production:
  - Replace sample_data imports with real API calls
  - Output to Google Sheets or a Notion page instead of stdout
  - Schedule with a cron job to run on the 1st of each month
"""

import anthropic
import json
from sample_data import THIS_MONTH


def pct_change(current, previous):
    if previous == 0:
        return 0
    return round(((current - previous) / previous) * 100, 1)


def format_data_for_prompt(data):
    """
    Turns the raw data dict into a clean structured block Claude can reason over.
    Includes calculated deltas so Claude doesn't have to do the arithmetic.
    """
    d = data
    g = d["ga4"]
    go = d["google_ads"]
    m = d["meta_ads"]
    k = d["klaviyo"]

    return f"""
POHJOINEN MARKETING DATA — {d['period']}
(All figures include month-over-month change vs previous period)

=== WEBSITE (GA4) ===
Sessions:         {g['sessions']:,}  ({pct_change(g['sessions'], g['sessions_prev']):+.1f}%)
Conversion rate:  {g['conversion_rate']}%  ({pct_change(g['conversion_rate'], g['conversion_rate_prev']):+.1f}%)
Revenue:          €{g['revenue']:,}  ({pct_change(g['revenue'], g['revenue_prev']):+.1f}%)

Top pages by sessions:
{chr(10).join(f"  {p['page']}: {p['sessions']:,}" for p in g['top_pages'])}

Channel breakdown:
{chr(10).join(f"  {c['channel']}: {c['sessions']:,} sessions, €{c['revenue']:,} revenue" for c in g['top_channels'])}

=== GOOGLE ADS ===
Spend:            €{go['spend']:,}  ({pct_change(go['spend'], go['spend_prev']):+.1f}%)
Clicks:           {go['clicks']:,}  ({pct_change(go['clicks'], go['clicks_prev']):+.1f}%)
Conversions:      {go['conversions']:,}  ({pct_change(go['conversions'], go['conversions_prev']):+.1f}%)
ROAS:             {go['roas']}x  ({pct_change(go['roas'], go['roas_prev']):+.1f}%)

Campaign breakdown:
{chr(10).join(f"  {c['name']}: €{c['spend']:,} spend, {c['roas']}x ROAS" for c in go['top_campaigns'])}

=== META ADS ===
Spend:            €{m['spend']:,}  ({pct_change(m['spend'], m['spend_prev']):+.1f}%)
Reach:            {m['reach']:,}  ({pct_change(m['reach'], m['reach_prev']):+.1f}%)
Conversions:      {m['conversions']:,}  ({pct_change(m['conversions'], m['conversions_prev']):+.1f}%)
ROAS:             {m['roas']}x  ({pct_change(m['roas'], m['roas_prev']):+.1f}%)

Campaign breakdown:
{chr(10).join(f"  {c['name']}: €{c['spend']:,} spend, {c['roas']}x ROAS" for c in m['top_campaigns'])}

=== EMAIL (KLAVIYO) ===
Emails sent:      {k['emails_sent']:,}  ({pct_change(k['emails_sent'], k['emails_sent_prev']):+.1f}%)
Open rate:        {k['open_rate']}%  ({pct_change(k['open_rate'], k['open_rate_prev']):+.1f}%)
Click rate:       {k['click_rate']}%  ({pct_change(k['click_rate'], k['click_rate_prev']):+.1f}%)
Revenue:          €{k['revenue_attributed']:,}  ({pct_change(k['revenue_attributed'], k['revenue_attributed_prev']):+.1f}%)
Unsubscribes:     {k['unsubscribes']:,}  ({pct_change(k['unsubscribes'], k['unsubscribes_prev']):+.1f}%)

Top campaigns:
{chr(10).join(f"  {c['name']}: {c['open_rate']}% open rate, €{c['revenue']:,} revenue" for c in k['top_campaigns'])}
"""


def generate_commentary(data_block, period):
    """
    The core AI step. Sends the formatted data to Claude and asks for
    the same commentary Arttu currently writes manually.
    """
    import urllib.request

    system_prompt = """You are a senior marketing analyst writing the commentary section 
of a monthly performance report for Pohjoinen, a Finnish outdoor gear retailer 
(hiking, camping, cycling, winter sports) with 180,000 email subscribers and 
~€1.8M annual marketing budget.

Your commentary must:
- Be written for the CMO (Hanna) who presents this to the CEO
- Be direct and specific — name the numbers, name the campaigns
- Flag what went well and what needs attention
- Note anything seasonal or time-sensitive
- Be concise — this is a report, not an essay
- Use plain business language, no jargon

Structure your response in exactly these four sections:
1. HEADLINE SUMMARY (2-3 sentences — the most important thing that happened this month)
2. WHAT WORKED (bullet points, specific and evidence-based)
3. WHAT NEEDS ATTENTION (bullet points, honest about problems)
4. RECOMMENDED ACTIONS FOR NEXT MONTH (3-5 concrete actions, prioritised)"""

    user_prompt = f"""Write the commentary section for the {period} marketing report 
based on this data:

{data_block}

Be specific. Reference actual numbers and campaign names."""

    import subprocess
    payload = json.dumps({
        "model": "claude-sonnet-4-6",
        "max_tokens": 1000,
        "system": system_prompt,
        "messages": [{"role": "user", "content": user_prompt}],
    })

    result = subprocess.run(
        [
            "curl", "-s",
            "https://api.anthropic.com/v1/messages",
            "-H", "Content-Type: application/json",
            "-H", "anthropic-version: 2023-06-01",
            "-d", payload,
        ],
        capture_output=True, text=True
    )

    data = json.loads(result.stdout)
    if "content" not in data:
        raise RuntimeError(f"API error: {data}")
    return data["content"][0]["text"]


def build_report(data):
    period = data["period"]
    g = data["ga4"]
    go = data["google_ads"]
    m = data["meta_ads"]
    k = data["klaviyo"]

    print(f"\n{'='*60}")
    print(f"  POHJOINEN MONTHLY MARKETING REPORT — {period}")
    print(f"{'='*60}\n")

    print("── NUMBERS AT A GLANCE ──────────────────────────────────\n")
    print(f"  Total revenue (GA4):    €{g['revenue']:,}  ({pct_change(g['revenue'], g['revenue_prev']):+.1f}% MoM)")
    print(f"  Sessions:               {g['sessions']:,}  ({pct_change(g['sessions'], g['sessions_prev']):+.1f}% MoM)")
    print(f"  Conversion rate:        {g['conversion_rate']}%  ({pct_change(g['conversion_rate'], g['conversion_rate_prev']):+.1f}% MoM)")
    print(f"  Google Ads ROAS:        {go['roas']}x  ({pct_change(go['roas'], go['roas_prev']):+.1f}% MoM)")
    print(f"  Meta Ads ROAS:          {m['roas']}x  ({pct_change(m['roas'], m['roas_prev']):+.1f}% MoM)")
    print(f"  Email revenue:          €{k['revenue_attributed']:,}  ({pct_change(k['revenue_attributed'], k['revenue_attributed_prev']):+.1f}% MoM)")
    print(f"  Email open rate:        {k['open_rate']}%  ({pct_change(k['open_rate'], k['open_rate_prev']):+.1f}% MoM)")

    print(f"\n{'─'*60}\n")
    print("── AI-GENERATED COMMENTARY (Claude) ────────────────────\n")
    print("  Generating commentary...\n")

    data_block = format_data_for_prompt(data)
    commentary = generate_commentary(data_block, period)

    for line in commentary.split("\n"):
        print(f"  {line}")

    print(f"\n{'='*60}")
    print("  Report complete.")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    build_report(THIS_MONTH)
