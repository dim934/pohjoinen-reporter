"""
Realistic sample data mimicking what Arttu manually pulls each month.
In production: replace each dict with a real API call to GA4, Meta, etc.
"""

THIS_MONTH = {
    "period": "May 2025",

    "ga4": {
        "sessions": 84200,
        "sessions_prev": 76400,
        "conversion_rate": 2.41,
        "conversion_rate_prev": 2.18,
        "revenue": 187400,
        "revenue_prev": 162300,
        "top_pages": [
            {"page": "/hiking-boots", "sessions": 12400},
            {"page": "/summer-tents", "sessions": 9800},
            {"page": "/cycling-helmets", "sessions": 7200},
        ],
        "top_channels": [
            {"channel": "Organic Search", "sessions": 31200, "revenue": 68400},
            {"channel": "Paid Search", "sessions": 24600, "revenue": 58900},
            {"channel": "Email", "sessions": 14800, "revenue": 38200},
            {"channel": "Paid Social", "sessions": 9400, "revenue": 14600},
        ],
    },

    "google_ads": {
        "spend": 38200,
        "spend_prev": 38200,
        "clicks": 18400,
        "clicks_prev": 16100,
        "impressions": 312000,
        "impressions_prev": 298000,
        "conversions": 441,
        "conversions_prev": 378,
        "roas": 4.91,
        "roas_prev": 4.25,
        "top_campaigns": [
            {"name": "Summer Hiking — Brand", "spend": 8400, "roas": 6.2},
            {"name": "Summer Hiking — Generic", "spend": 14200, "roas": 4.8},
            {"name": "Cycling — Generic", "spend": 9800, "roas": 3.9},
            {"name": "Camping — Retargeting", "spend": 5800, "roas": 5.1},
        ],
    },

    "meta_ads": {
        "spend": 22600,
        "spend_prev": 24100,
        "reach": 218000,
        "reach_prev": 204000,
        "clicks": 9200,
        "clicks_prev": 8800,
        "conversions": 198,
        "conversions_prev": 201,
        "roas": 2.84,
        "roas_prev": 3.12,
        "top_campaigns": [
            {"name": "Summer Awareness — Video", "spend": 8200, "roas": 2.1},
            {"name": "Hiking Retargeting", "spend": 7400, "roas": 4.2},
            {"name": "New Arrivals — Cycling", "spend": 7000, "roas": 2.3},
        ],
    },

    "klaviyo": {
        "emails_sent": 184000,
        "emails_sent_prev": 179000,
        "open_rate": 28.4,
        "open_rate_prev": 26.1,
        "click_rate": 4.2,
        "click_rate_prev": 3.8,
        "revenue_attributed": 38200,
        "revenue_attributed_prev": 31400,
        "unsubscribes": 420,
        "unsubscribes_prev": 390,
        "top_campaigns": [
            {"name": "May hiking season launch", "open_rate": 34.1, "revenue": 14200},
            {"name": "Cycling gear new arrivals", "open_rate": 26.8, "revenue": 9800},
            {"name": "Spring clearance — last chance", "open_rate": 31.2, "revenue": 8400},
        ],
    },
}
