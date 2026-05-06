# Design Notes

GhostTrail uses a restrained operator-console aesthetic. ASCII art appears only at meaningful workflow transitions:

- Startup: the authorized trace pipeline
- Simulation: a scope radar motif for local-only trace mapping
- Warning: an authorization gate
- Reporting: an evidence flow
- Completion: a sealed trace

The project avoids unrelated skulls, meme art, distro art, and constant animation. Visuals reinforce state and function.

## Safety Decisions

- JSON-only MVP keeps parsing predictable and dependency-light.
- The simulator never opens sockets, executes probes, authenticates, or touches real infrastructure.
- Plans require a non-trivial authorization statement and at least one declared scope item.
- Reports explicitly describe the simulation-only model.
