# BrandPulse plugin

Ask your AI assistant what to fix first on a website. BrandPulse runs live checks and returns the three things to fix first.

| Tool | What it answers |
|---|---|
| `top_three_fixes` | What should I fix first? |
| `check_ai_answers` | Do ChatGPT, Gemini and Google AI Mode name this business? |
| `check_rankings` | Where does this site show on Google? |
| `find_keywords` | Which buyer searches can this business win? |
| `check_links` | Who links to this site, and which links are broken? |
| `check_site_health` | Can Google and AI tools read this site? |
| `check_google_profile` | How does my Google Business Profile compare with the top 3 nearby? |
| `check_search_positions` | Where am I on Google for these 1 to 10 searches? |
| `check_all_pages` | Which pages of my site do not open or have no title? (two calls: start, then result) |

- **Network:** the plugin calls one address, `https://brandpulse.ai/mcp`.
- **Permissions:** none. There is no sign-in, no key, no hook and no local code. Every tool only reads public data.
- **Data sent:** the website, country, business name, service, city or topic of the check. See https://brandpulse.ai/privacy.
- **Limit:** free, with one shared monthly limit for new checks. Saved checks stay available for 7 days.
- **Support:** https://brandpulse.ai/contact

License: MIT
