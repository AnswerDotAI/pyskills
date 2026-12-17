r"""How to create pyskill modules (`pkg.skill`, `pkg.guidance`, named skills) and generate `llms.txt` from them.

notation: /why

## Human vs LLM docs

Audience|Web|Python|Source
-|-|-|-
Human|`README.md`, `index.html`|`doc(pkg)`|`ship/index.ipynb` (fastship) or `pkg/__init__.py`
LLM|`llms.txt`|`doc(pkg.skill)`|plain `pkg/skill.py` (never notebook-generated)

- human pitch, install, narrative: never in `skill.py` or `llms.txt`
- `doc(pkg)`: `__init__.py` docs, API, module summaries (`_modidx.docs` or `pkg_mods`, `skill.py` optional); `LLM docs: doc('pkg.skill')` via `find_spec_noimport` if present    /no import-time `allow()` side effects

## Module roles

- `pkg.skill`: library-wide LLM guide, cross-ref index, optional curated `__all__` and `allow()`; single source for `doc(pkg.skill)` and `llms.txt`
- `pkg.guidance`: companion docstring module for domain principles, judgement, or agent conduct (e.g. `fastanki.guidance` card design, `cordslite.guidance` read-only Discord conduct); no entry point    /no `list_pyskills()` clutter; route from `pkg.skill` (`Creating cards for a user: MUST read doc(pkg.guidance)`); auto-promoted to `## Docs` in `doc(pkg.skill)` and `llms.txt` (`llms-guidance.txt`)
- named skills (`fastcore.editskill`, `dialoghelper.solveitskill`, `pyskills.createskill`, multi-skill bundles like `aai_pyskills.*`): subsystem tools, host-harness prompts, or secondary guides; never collide with `pkg.skill` or `llms.txt`
- internal modules: prefix with `_` (`_helpers.py`) so `doc()`, `xdir()`, and `llms.txt` skip them uniformly
- `allow()` in `pkg.skill`: runtime sandbox boundary only, never emitted to `llms.txt`    /lets `cordslite.skill` document the full library while allowing only reads in sandboxes

## `pkg/skill.py` structure and entry point

- docstring: first paragraph = `list_pyskills()` catalog entry (only part read pre-import) and `llms.txt` `> summary` (one tight line); body = compact guide (`doc(aai_pyskills.write_llms)`; `/why` only when not obvious)
- body headings: use `###`+ only (never `#` or `##`)    /keeps single `# pkg` and `## Section` valid in `llms.txt` and avoids colliding with `doc()`'s own `# module` / `## types:` / `## docs:` headings
- docs index: `pkg._modidx.docs`, when present, is final for `doc(pkg)` and `doc(pkg.skill)` (no auto-discovery)
- `__docs__`: fallback `skill.py` catalog without `_modidx.docs` (`ast.literal_eval`, zero import): `{Section: [mod_str | (title, href[, desc]), ...] | {desc?, items?, Sub: ...}}`
- auto-discovery (when `_modidx.docs` absent): unlisted `pkg.guidance` first under `## Docs`; remaining public modules under `## API`
- `__base_url__`: optional base URL (trailing `/`); fallback: `fastship.llms` `base_url` or `[project.urls].Documentation` in `doc()`
- `__all__`: optional curated public API (`import *`)
- `doc()`, `xdir()`: `__all__`, else non-private names defined (not imported) in module, plus explicitly imported sibling submodules

```python
r'''One-line summary for `list_pyskills()` and `llms.txt`.

- workflow, idioms, gotchas; Creating X: MUST read `doc(mypkg.guidance)`
'''

__base_url__ = 'https://example.com/mypkg/'   # optional
# __docs__ = {'Docs': ['mypkg.core', ('Quickstart', 'start.md', 'First steps')]}  # optional override
```

- entry point in `pyproject.toml` (only for skills agents should discover via `list_pyskills()`):

```toml
[project.entry-points.pyskills]
my_skill = "mypkg.skill"    # key: any name
```

## Generating `llms.txt` (`fastship.llms`)

- layout: `# <pkg>`, `> <first para>`, `Base URL: <url>/`, body verbatim, `## <section>` (optional summary, `### <sub-section>`); plumbing: `doc(fastship.llms)`
- URLs: `mod_urls` and doc links relative to `base_url` (`llms_txt`, `exhash.open_doc` resolve via `Base URL:`); external `https://...` stays absolute
- companions (`llms-*.txt`): modules without `mod_urls` whose docstring has body text (`guidance.py` → `llms-guidance.txt`, `createskill.py` → `llms-createskill.txt`), AST-read, zero imports; served verbatim by `fastship`
- commands: `ship-docs` → `_docs/llms*.txt` (authored `ship/llms.txt` copied verbatim); `ship-export` → `pkg/_modidx.py` `docs` (`sync_pkg_docs`); `ship-llms [path] [--out ...] [--base-url ...]` prints or writes standalone (`project_llms`, `pkg_llms`)

## What goes where

- `skill.py` docstring: pieces, how they fit, workflow, shared constraints, when to use what; no parameter tables, defaults, result fields, or per-operation recipes    /`doc(module)` and published `.md` pages list the API
- skill and API docs together: every tool-specific behaviour, limit, failure mode, default
- parameter contracts: docments beside signature
- operation docstring: operation-wide behaviour, errors, when to use, result structure; result fields there or on result type
- explanations, executable lessons: notebook narrative; fastship: `doc(fastship.notebooks)` before editing
- live-object inspection: state why in domain terms (browser: input events, readiness, resource ownership; API client: generated params and bound account/repo defaults live on instance, not class)
- custom namespace display (e.g. fastspec groups): explain how to descend

## Dynamic APIs

- `__dir__`: truthful, safe; supported names only, runs no operation
- generated callable: effective signature as `__signature__`, with name and instance-specific docs
- `Annotated` descriptions: carried with generated params into `docments` and delegated wrappers
- never document via `type(operation).__call__`    /loses generated signature, defaults
- `__pyskill_doc__(self)`: return Markdown for `doc(obj)` when introspection misses API details (e.g. GraphQL enum values); no requests. `_repr_markdown_` controls notebook display only

## Check rendered output

- inspect rendered `doc()`, not source: `pkg.skill`, `pkg.guidance`, classes, bound methods, return types, generated ops, long docs; check `ship-llms` / `project_llms()` and companions too
- shortening a skill: every removed fact stays findable (move missing contracts into owning API docs first; keep short domain discovery workflow)
- discovery or rendering gap: fix it; never add a manual inventory as workaround
- generated clients: check docs on locally built objects needing no request    /documenting mustn't spend tokens, mutate remote state, or open a browser

## Without packaging

- folder-local (where host enabled): public top-level `.py` module or package (`__init__.py`) in `_pyskills/` of opening folder or ancestor (stops at deepest containing `$HOME` or optional `root`; skips unreadable); no `pyproject.toml`, install, or entry point; package submodules = implementation; `_name` = private
- host: `enable_local_skills(opening_folder, root=None)` at startup before tool layer (e.g. `%load_ext pyskills`); scope fixed when dialog moves; details: `doc(enable_local_skills)`, `doc(pyskills.core)`
- user-wide (personal skills; skills shared across isolated uv venvs): `pyskills_dir()`, typically `~/.local/share/pyskills/`; first `import pyskills` creates dir and writes `.pth` to `site-packages`
- `register_pyskill('my_local.skill', docstring, code=module_source)`: creates skill + entry point there; `disable_pyskill`, `enable_pyskill`: hide, show, files kept
"""
