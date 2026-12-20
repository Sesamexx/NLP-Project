# TrajKV-SLM · Instructions for project agents

Read [AGENT_HANDOUT.md](AGENT_HANDOUT.md) before editing, running experiments, or interpreting results. [README.md](README.md) is the short team guide. Keep technical details in the handout.

**Reporting to teammates.** State clearly if any component is simulated, only a subset was used, the full protocol was not followed, or evidence is incomplete. Explain what ran, how much data it covered, what the result shows and what remains untested. A short explanation in plain language is enough. When results have different scopes, make clear which explanation applies to which result. The team decides how to use the findings. Keep earlier pilot code and results out of the team package.

Check the run manifest and summary for actual counts and limitations. `status=complete` means the program finished. `--limit 0` traverses eligible inputs. `full` selects all pages of a document. Check the evaluation set separately before claiming full coverage.

Work from this directory. Preserve shared interfaces, use one runner, keep heavy imports lazy, and run the offline checks in the handout. Humans own Git naming and publication. Without a fresh explicit request, do not stage, commit, push, create branches or remotes, set author identity, publish artifacts, or start paid GPU instances. Keep code, paths, fixtures, config keys and JSON output in English ASCII. UTF-8 is allowed in communication documents. Exclude raw runs, weights, data, machine paths and credentials.
