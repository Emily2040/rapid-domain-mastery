# A2A, ACP, and MCP

## MCP
Use MCP for external tools, live docs, browser control, repositories, trackers, and databases.

This pack assumes MCP is the right way to give an agent live access to:
- documentation
- search
- browser tasks
- APIs
- issue trackers
- cloud tooling

## A2A
A2A is for agent-to-agent interoperability. This pack does not implement an A2A server, but its modular skill design is suitable for agents that delegate or cooperate through A2A-compatible systems.

## ACP
ACP is for connecting agent runtimes and client applications such as editors or shells. This repository is not an ACP runtime. It stays ACP-friendly by keeping workflow knowledge in portable files instead of hardwiring UI assumptions.
