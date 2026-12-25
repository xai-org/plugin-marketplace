# Rule Audit

Ask Grok Build to check one system prompt for contradictions, gaps and priority ambiguities.

> Audit prompts/support.md for conflicting rules. Show the rule pairs and explain the findings.

The skill needs Python 3.9+ and a local installation of [rule-audit](https://pypi.org/project/rule-audit/0.5.0/). To reproduce the release used for testing, install it in your Python environment with `python3 -m pip install rule-audit==0.5.0`. The adapter accepts versions from 0.3.1 and reports the runtime it used.

The audit reads the named file locally. It makes no network or model calls. The report can include prompt excerpts in the Grok Build conversation. Use only a prompt you are comfortable sharing there.

The analyzer uses lexical rules. Review the cited pairs in context. A lower score does not establish that the prompt is safe or correct.

The [skill and Python adapters](https://github.com/hermes-labs-ai/rule-audit/tree/015a25f678ed6daf10de289732a166085e78b29d/skills/rule-audit) come from the MIT-licensed 0.5.0 release. The Grok instructions use the installed skill directory and omit the package download fallback. The Python adapters are unchanged. This bundle includes only the on-demand skill. It has no hooks, MCP servers or background processes.
