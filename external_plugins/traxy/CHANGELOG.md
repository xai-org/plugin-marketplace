# Changelog

## 1.6.29

An assistant may launch a campaign, turn one on, change how it sends, its sequence or destination, approve a plan, turn Add new leads or HeyReach on, pick an A/B winner and resume a sequence a person paused, each only on the person's explicit yes. traxy is turning this on gradually on the traxy MCP connector; until then, and on connections where a person does these, `traxy_launch_campaign` answers `launched: false` with the review link and the others answer `PERSON_ONLY` with a link, which the assistant gives the person. Billing, the plan and the team stay with a person. A campaign with a gift step launches only in the campaign builder. The `claude/` and `chatgpt/` folders still hand every launch to the person, so their skills are unchanged.

## 1.6.28

A campaign in `AUTO` mode is the person's go: an assistant writes and saves the messages of every lead waiting there with no yes per lead, in a scheduled run too, and leaves only the leads it is unsure about unwritten. Each lead goes out once written. In an approval campaign the messages still wait for the person unless their rules say to approve. The `claude/` and `chatgpt/` folders send nothing automatically, so their skills are unchanged.

## 1.6.27

An assistant can mark a lead in a campaign as meeting booked, or as replied, after the person tells it so and agrees, with `traxy_act_on_campaign_leads`. It works after the lead's sequence finished too. traxy is turning it on gradually; until then the call answers `NOT_AVAILABLE` and the person marks the lead in traxy. The `claude/` and `chatgpt/` folders do not include that tool, so their skills still leave marking to the person.

## 1.6.26

The Claude directory folder no longer publishes the `network` field or MCP request headers. Sign-in stays OAuth. Submit the `claude/` folder, not the repository root. The `chatgpt/` folder is a separate package at version 0.2.0 for the ChatGPT submission. It is not this version.

## 1.6.25

Five account skills join the package: a weekly account audit, a daily lead-volume check, a weekly creator pass, lead-list hygiene, and team, billing and integrations. The outbound skill no longer claims those jobs. `traxy_get_lead_flow` reads today's target and how many leads are in. An assistant still writes at most 5 message texts per lead, never resumes a sequence a person paused, and cannot mark a meeting as booked.

## 1.6.24

The outbound skill matches the live tools. Listed-only clients run a found read through `traxy_call_tool` and a found change through `traxy_call_changing_tool`. A person-only tool returns `reviewUrl`. An assistant writes at most 5 message texts per lead. Launch is Launch campaign, then Launch campaign again in "Saved. Launch the campaign now?". The assistant never resumes a sequence a person paused.

## 1.6.23

First public package of the traxy skills and the traxy MCP connector. The version matches the traxy outbound skill. The client-report skill in this package has no version of its own.
