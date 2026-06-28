# Pohjoinen Monthly Marketing Reporter

A tool that automatically generates the written commentary section of a monthly marketing report — the part that currently takes a marketing analyst 2 full days to write by hand.

It takes structured data from GA4, Google Ads, Meta Ads, and Klaviyo, calculates month-over-month changes, and sends everything to Claude (Anthropic's AI) which writes a structured analyst report in seconds.

---

## How it works

There are two files:

**`sample_data.py`** — contains the marketing data for the month. In this demo it uses realistic sample numbers. In production you would replace these with real API calls to GA4, Google Ads, Meta, and Klaviyo.

**`reporter.py`** — reads the data, calculates all the month-over-month changes, formats everything into a structured prompt, and sends it to Claude. Claude returns a written commentary with four sections: headline summary, what worked, what needs attention, and recommended actions for next month.

---

## Setup

**1. Make sure you have Python installed**

```bash
python --version
```

If you see something like `Python 3.11.2` you are good. If not, download it from [python.org](https://python.org).

**2. Install the one dependency**

```bash
pip install anthropic
```

**3. Get an Anthropic API key**

Go to [console.anthropic.com](https://console.anthropic.com), sign up, and create an API key. It will look like `sk-ant-...`

**4. Set the API key as an environment variable**

On Mac/Linux:
```bash
export ANTHROPIC_API_KEY=sk-ant-your-key-here
```

On Windows:
```bash
set ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**5. Run it**

```bash
python reporter.py
```

---

## What the output looks like

```
============================================================
  POHJOINEN MONTHLY MARKETING REPORT — May 2025
============================================================

── NUMBERS AT A GLANCE ─────────────────────────────────────

  Total revenue (GA4):    €187,400  (+15.5% MoM)
  Sessions:               84,200    (+10.2% MoM)
  Conversion rate:        2.41%     (+10.6% MoM)
  Google Ads ROAS:        4.91x     (+15.5% MoM)
  Meta Ads ROAS:          2.84x     (-9.0% MoM)
  Email revenue:          €38,200   (+21.7% MoM)
  Email open rate:        28.4%     (+8.8% MoM)

── AI-GENERATED COMMENTARY (Claude) ────────────────────────

  1. HEADLINE SUMMARY
  ...

  2. WHAT WORKED
  ...

  3. WHAT NEEDS ATTENTION
  ...

  4. RECOMMENDED ACTIONS FOR NEXT MONTH
  ...
```

---

## How to connect real data

Right now `sample_data.py` has hardcoded numbers. To make this production-ready, replace each section with a real API call:

- **GA4** — [Google Analytics Data API](https://developers.google.com/analytics/devguides/reporting/data/v1)
- **Google Ads** — [Google Ads API](https://developers.google.com/google-ads/api/docs/start)
- **Meta Ads** — [Meta Marketing API](https://developers.facebook.com/docs/marketing-apis)
- **Klaviyo** — [Klaviyo REST API](https://developers.klaviyo.com/en)

Each API returns data in a similar shape to what is already in `sample_data.py` — sessions, spend, conversions, revenue. The rest of the script stays the same.

---

## How to automate it

To run this automatically on the 1st of every month without touching it:

On Mac/Linux, add a cron job:
```bash
crontab -e
```
Then add this line:
```
0 8 1 * * cd /path/to/pohjoinen-reporter && python reporter.py
```

This runs the script at 8am on the 1st of every month.

---

## Cost

Each run makes one API call to Claude. At current Anthropic pricing this costs roughly €0.01–0.02 per run. For monthly use the cost is essentially zero.
