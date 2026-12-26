# Trelden Plant

Use the Trelden Plant plugin in Grok Build to connect two hosted Streamable HTTP servers.
No local code, API keys, credentials, or desktop installation are required. Review tool calls before sending inputs.

| Server | Endpoint | Tools |
| --- | --- | --- |
| Plant Checks | https://trelden.com/mcp | Inspect PCF exports, check a line list, compare a P&ID register with a model export. |
| Plant Design | https://trelden.com/mcp/design | Draft a process flow diagram, balance streams, size piping, explore rack and equipment layouts, estimate quantities and look up engineering rules. |

Try asking for a fictional line list with a duplicated line number. Review the data before running the check.

## Data handling

Only send approved nonconfidential inputs. Each hosted operation requires explicit consent for those inputs through `acceptHostedProcessing`.
Trelden processes submitted data on its servers. The service is rate limited and counts usage in aggregate.
Do not send customer documents, secrets or personal data. Results are preliminary and require review by a qualified engineer.

[Setup and examples](https://trelden.com/plugins) · [Public manifests](https://github.com/engmsaleh/trelden-mcp) · [Privacy](https://trelden.com/privacy#checks) · [Terms](https://trelden.com/terms)

Copyright © 2026 Trelden. Proprietary. All rights reserved.
