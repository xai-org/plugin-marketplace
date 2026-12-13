# Little Canary

Ask Grok Build to screen a text you select for prompt injection and report which checks ran. The skill distinguishes a routing verdict from behavioral coverage. It has no automatic hooks, server registration or install scripts.

Install [Little Canary 0.5.1](https://pypi.org/project/little-canary/0.5.1/) separately. Ask “Run the Little Canary offline replay and show both verdicts” for a check using packaged recordings. A successful replay does not establish that a live model is available.

For live screening, the example sends only the chosen input to a local Ollama instance at `http://127.0.0.1:11434` using the already installed qwen2.5:1.5b model. No credentials are required. Keep sensitive text outside the chat and run the CLI locally if needed. Remote backends can receive raw input. The skill does not configure one.

Adapted from [the Hermes Labs on-demand skill](https://github.com/hermes-labs-ai/little-canary/tree/93a7747db03d59bb6543ade06df302d2a5b64812/plugins/claude-code/skills/little-canary) with host references changed for Grok Build and an explicit CLI version check. Distributed under [Apache 2.0](LICENSE).
