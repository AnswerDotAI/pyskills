"""Python-native skills system

pyskills is a plugin system that lets Python packages register "skills" (units of LLM-usable functionality) via standard [entry points](https://packaging.python.org/en/latest/specifications/entry-points/). An LLM harness (e.g. solveit) discovers available pyskills without importing them, reads lightweight descriptions via AST inspection, and selectively loads chosen pyskills into context using standard imports.

It includes `list_pyskills()` for discovery, `doc()` for rendering module/class/function documentation in LLM-friendly format, `xdir()` for listing a module or class's public symbols, `pyskills.llms` (`pyskills-llms`) for generating `llms.txt` and companion `llms-*.txt` files from `pkg/skill.py`, and an `allow()` system for registering safe callable access in sandboxed environments. Skills can be installed as regular packages with entry points, or dropped into an XDG data directory for quick local use.

Modules:

- `pyskills.core`: Skill discovery, LLM-friendly doc rendering, the allow registry, and pyskill registration
- `pyskills.createskill`: How to create pyskill modules (`pkg.skill`, `pkg.guidance`, named skills) and generate `llms.txt` from them.
- `pyskills.docs`: One-way resolution of `[tool.docs]` and `docs_dir` into `llms.txt`, `pkg/_modidx.py`, and Quarto `sidebar.yml`, plus `{{< doc ... >}}` shortcode expansion
- `pyskills.skill`: Python packages register tool modules as pyskills. `list_pyskills()` lists installed skills and one-line descriptions without imports. Load a module with a normal import, then read `doc(module)`."""

__version__ = "0.0.44"


from .core import *
