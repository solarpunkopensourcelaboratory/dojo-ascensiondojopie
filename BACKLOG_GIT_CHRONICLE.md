# Parked Concept: Dojo Ascension — Timeline Chronicle

**Status:** Parked. This concept is not part of the active Stagecraft Code Dojo
vertical slice.

The Git Time-Chronicle JRPG would make a repository's commit DAG the overworld.
Possible encounters and mechanics include:

- **Three-Tree Crafting:** use `status`, `add`, and `commit` to move work through
  the working tree, index, and commit history.
- **Timeline split:** use `switch -c` to open a branch path.
- **Pocket dimension:** use `stash` and `pop` to set work aside and restore it.
- **Cherry-pick heist:** retrieve one selected change from another timeline.
- **Merge vs. rebase:** reunite branches through distinct history paths.
- **Reset vs. revert:** contrast moving a branch pointer with recording an
  undoing change.
- **Fetch vs. pull:** inspect remote changes before integrating them.
- **Echo Archive:** use `reflog` to recover recently moved references.

## Engineering note

If this concept is revisited, evaluate a custom in-memory JavaScript DAG
simulator for the teaching model before adopting a Git library. A simulator can
make history transitions, conflicts, and undo behavior explicit and
deterministic without operating on a learner's real repository. This is a
design direction to evaluate, not an implementation decision.
