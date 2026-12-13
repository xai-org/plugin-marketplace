# LintLang Audit

This Grok Build plugin provides the LintLang audit skill. It is adapted from the
official Hermes Labs LintLang 0.10.0 release commit
`cdc8a88c1fb212a5384728ab0a2f5e4ca74107c9`, from
`integrations/claude-code/skills/lintlang-audit/SKILL.md`.

The Grok Build version omits Claude hook instructions and requires LintLang
0.10.0 or later. Check with `lintlang --version` before the first scan.

The skill runs only when requested and uses the released LintLang CLI. Scans are
deterministic and offline. See <https://lintlang.ai/> and the upstream source at
<https://github.com/hermes-labs-ai/lintlang/tree/cdc8a88c1fb212a5384728ab0a2f5e4ca74107c9/integrations/claude-code/skills/lintlang-audit>.
