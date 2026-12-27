title: Let Claude operate the app
about: Connect Claude or another assistant through MCP, and ask in plain words.

The app has a server for the [Model Context Protocol](https://modelcontextprotocol.io). With it an assistant can do what you do with the
mouse.

## 1. Switch it on

Open Settings, Control by other programs and switch on **Control through MCP**.

## 2. Connect Claude Code

```bash
claude mcp add --transport http perfect-sdr http://127.0.0.1:7373/mcp
```

Other programs need the same address, and Streamable HTTP as the way. With an **MCP password**, **Add to Claude Code** copies the whole command.

## 3. Ask

- "Scan 2 m and tell me what is on the air."
- "When is the next ISS pass above 40 degrees? Record it."
- "Which countries did I work on 40 m but not have confirmed?"
- "Log Q1ABC, 59 both ways, on the frequency I am listening to."
- "Read FT8 on 20 m for five minutes and list the countries."
- "Make a QSL card for my last contact."

## What it cannot do

It cannot switch on **Send on the air**, **Allow transmitting** or the microphone. Only you can, in the app.

The server listens only on your computer. Another computer in your network can connect if you enter its address and a
password. Without a password any program on your computer can connect while it is on.
