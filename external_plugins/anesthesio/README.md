# Anesthesio plugin for Grok Build

Connect Grok Build to [Anesthesio](https://anesthesio.com), the anesthesia job
marketplace for CRNAs, anesthesiologists, and certified anesthesiologist
assistants (CAAs).

## Installation

In Grok Build, open `/plugin`, search for **Anesthesio**, and install.

On first connection, Grok opens the Anesthesio sign-in in your browser. Sign in
with an Anesthesio account (a free account works) and approve the permissions
you want to grant. No API key is needed and nothing should be pasted into chat.

## What you get

**MCP server** `anesthesio` at `https://anesthesio.com/api/mcp` (Streamable
HTTP, OAuth 2.1). The plugin ships no skills, hooks, commands, or local code.

### Tools

| Tool | What it does | Writes data |
|---|---|---|
| `search_anesthesia_jobs` | Search current public job listings by role, location, job type, and minimum salary | No |
| `get_anesthesia_job` | Read the public details of one listing by its reference code | No |
| `get_salary_insights` | Aggregated compensation context from current listings by role and location | No |
| `list_saved_jobs` | Read the jobs saved in your own Anesthesio account | No |
| `get_my_alerts` | Read the job alerts in your own Anesthesio account | No |
| `create_job_alert` | Save a search and optional email alert in your account | Yes |
| `prepare_job_post_draft` | Save a private job-post draft in your account (recruiters) | Yes |

Anesthesio never applies to a job, publishes a listing, or starts a purchase on
your behalf. Search results link to the job page on anesthesio.com, where you
review and apply yourself.

## Authentication

The plugin connects only to `https://anesthesio.com/api/mcp`. Authentication is
OAuth 2.1 with Dynamic Client Registration; the server advertises its
authorization server through OAuth protected-resource metadata.

Network endpoints:

- `https://anesthesio.com/api/mcp` - hosted MCP (Streamable HTTP)
- `https://anesthesio.com/.well-known/oauth-protected-resource/mcp` - OAuth
  protected-resource metadata
- `https://pudavpbgmwvsmqpmbdug.supabase.co/auth/v1/oauth/authorize`,
  `/oauth/token`, `/oauth/clients/register` - Anesthesio's authorization
  server (Supabase Auth), OAuth 2.1 + DCR
- `https://anesthesio.com/oauth/consent` - human sign-in and consent

Credentials: an Anesthesio account. The access token is sent as
`Authorization: Bearer` on `/api/mcp`. No API key or secret is stored in the
plugin. Permissions are granted per scope on the consent screen
(`jobs:search`, `salary:read`, `alerts:read`, `alerts:write`,
`saved-jobs:read`, `job-drafts:write`), and account tools only reach the
signed-in user's own data.

## Support and policies

- Docs: https://anesthesio.com/agents
- Support: https://anesthesio.com/help
- Privacy: https://anesthesio.com/privacy
- Terms: https://anesthesio.com/terms

## License

Proprietary. Use of the hosted MCP is governed by Anesthesio's terms.
