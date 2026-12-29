---
name: genmagic
description: Make images, logos, video clips, voiceovers and music with the GenMagic MCP tools, or change ones made there. Use when the user asks for GenMagic, or needs a real picture, clip or sound for the project and has GenMagic connected.
---

# Making media with GenMagic

The tools come from GenMagic's hosted MCP server. If a tool asks for sign-in, tell the user to connect GenMagic in
`/mcps` and choose Allow in the browser. Never ask for a password or a key in the chat.

## Say the price first

Results are paid from the user's GenMagic balance. Before a video or several pictures, name the model and its price
(`list_models`, or `create_batch` with `estimate_only`) and wait for a yes. Use the default model unless the user names one.

## Which tool

| The user wants | Tool |
| --- | --- |
| A picture, or a change to one | `generate_image` |
| A logo or icon | `generate_image` with `type: "logo"` |
| A background removed | `remove_background` |
| A video clip | `create_video`, then `get_video` |
| A change to a clip made there | `edit_video` |
| Many pictures or clips at once | `create_batch`, then `get_batch` |
| A script read aloud | `generate_speech` |
| Music | `generate_music` |
| Their own photo used | `add_pictures` gives a link, `my_pictures` reads what they added |
| Their balance, or more credit | `check_balance` |

## Work that takes a while

`create_video` returns an id and charges nothing yet. Call `get_video` with that id: it waits with you and returns the clip,
which is charged once. Never start the same clip again because it is slow. A clip that fails is not charged.

## Put it in the project

Save the finished file in the folder the project uses for media, with a clear name. Write alt text for pictures. Check a
logo at a small size. If a link has expired, read the result again instead of making it again.
