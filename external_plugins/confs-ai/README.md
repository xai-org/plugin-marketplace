# Confs.ai plugin for Grok Build

Connects Grok Build to [Confs.ai](https://confs.ai/events/ai): a daily-updated calendar of curated AI, tech, founder, investor and growth events across 33 cities, plus major annual conferences.

## Installation

In Grok Build, open `/plugin`, search for **Confs.ai**, and install.

No sign-in or API key is required. Once installed, ask things like:

- "What AI events are happening in San Francisco this week?"
- "Find free founder dinners in NYC this weekend that don't require approval."
- "Show upcoming Google DeepMind, Anthropic or OpenAI events in SF."
- "List upcoming AI and security conferences in 2027."
- "Submit my event https://lu.ma/example (host@company.com) to Confs.ai."

## Tools, prompts & resources

- **Tools:** `get_this_week`, `search_events`, `list_conferences`, `get_event`, `list_filters`, `submit_event`
- **Prompts:** `plan_my_week`, `lab_and_vc_events`, `submit_my_event`
- **Resources:** `confs://filters`, `confs://events/{city}/this-week`, `confs://event/{city}/{slug}`, `confs://conferences/{vertical}`
