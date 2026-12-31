# Release notes

<!-- do not remove -->

## 0.0.61

### Bug Fixes

- Fix `allow` recursion on callable instances and wrap inherited class methods ([#94](https://github.com/AnswerDotAI/pyskills/pull/94)), thanks to [@jph00](https://github.com/jph00)


## 0.0.60

### New Features

- Preserve authored module structure and document cached properties without evaluating them ([#93](https://github.com/AnswerDotAI/pyskills/pull/93)), thanks to [@jph00](https://github.com/jph00)


## 0.0.59

### New Features

- Use one dictionary format for documentation catalogs ([#92](https://github.com/AnswerDotAI/pyskills/pull/92)), thanks to [@jph00](https://github.com/jph00)


## 0.0.58

### Bug Fixes

- Show the exception name only once for failed symbol lookups ([#91](https://github.com/AnswerDotAI/pyskills/pull/91)), thanks to [@jph00](https://github.com/jph00)


## 0.0.57

### Bug Fixes

- Document unpacked assignments under the correct heading ([#90](https://github.com/AnswerDotAI/pyskills/pull/90)), thanks to [@jph00](https://github.com/jph00)


## 0.0.56

### Bug Fixes

- Render multiple shared parameter groups in API documentation ([#89](https://github.com/AnswerDotAI/pyskills/pull/89)), thanks to [@jph00](https://github.com/jph00)


## 0.0.55

### Bug Fixes

- Handle deferred annotations when displaying documentation ([#88](https://github.com/AnswerDotAI/pyskills/pull/88)), thanks to [@jph00](https://github.com/jph00)


## 0.0.54

### New Features

- Document cached properties and expose parsed package sources ([#87](https://github.com/AnswerDotAI/pyskills/pull/87)), thanks to [@jph00](https://github.com/jph00)


## 0.0.53

### New Features

- Render documentation catalogs as Markdown with render_docs ([#86](https://github.com/AnswerDotAI/pyskills/pull/86)), thanks to [@jph00](https://github.com/jph00)


## 0.0.52

### Bug Fixes

- Find sibling modules in docfind searches ([#85](https://github.com/AnswerDotAI/pyskills/pull/85)), thanks to [@jph00](https://github.com/jph00)


## 0.0.51

### Bug Fixes

- Search property documentation without running getters ([#84](https://github.com/AnswerDotAI/pyskills/pull/84)), thanks to [@jph00](https://github.com/jph00)


## 0.0.50

### Bug Fixes

- Use the supplied source for module documentation ([#83](https://github.com/AnswerDotAI/pyskills/pull/83)), thanks to [@jph00](https://github.com/jph00)


## 0.0.49

### New Features

- Bound local skill search by HOME/root, skip unreadable files, load via `spec_from_file_location`, and guard site-packages checks ([#82](https://github.com/AnswerDotAI/pyskills/issues/82))


## 0.0.48

### New Features

- Add IPython extension and pin fastaudit>=0.2.10 ([#80](https://github.com/AnswerDotAI/pyskills/pull/80)), thanks to [@jph00](https://github.com/jph00)
- Added explicit from .core import __all__ ([#64](https://github.com/AnswerDotAI/pyskills/pull/64)), thanks to [@kafkasl](https://github.com/kafkasl)


## 0.0.47

### New Features

- Make `doc(obj)` describe an object’s API rather than display its contents ([#79](https://github.com/AnswerDotAI/pyskills/pull/79)), thanks to [@jph00](https://github.com/jph00)


## 0.0.46

### New Features

- Move test fixtures out of pyskills.skill into private _demo module ([#78](https://github.com/AnswerDotAI/pyskills/pull/78)), thanks to [@jph00](https://github.com/jph00)
- Tighten pyskills.skill LLM docstring ([#77](https://github.com/AnswerDotAI/pyskills/pull/77)), thanks to [@jph00](https://github.com/jph00)


## 0.0.45

### New Features

- Render package doc catalogs from _modidx.docs and migrate to fastship ([#76](https://github.com/AnswerDotAI/pyskills/pull/76)), thanks to [@jph00](https://github.com/jph00)
- Remove pyskills.llms, pyskills.docs, pyskills-llms CLI, pyyaml dependency, and Quarto workflow after moving to octavo ([#75](https://github.com/AnswerDotAI/pyskills/issues/75))


## 0.0.44

### New Features

- Add `py_fences` and `clean_doc_md` to strip directives and hidden python fences, and skip hidden markdown strings in `mod_items` ([#74](https://github.com/AnswerDotAI/pyskills/issues/74))


## 0.0.43

### New Features

- Add `mod_items`, DocLookup, `mod_syms`, and `write_modidx`; support C descriptors and `split_first_para` ([#73](https://github.com/AnswerDotAI/pyskills/issues/73))


## 0.0.42

### New Features

- Add `mod_page`, module support in `expand_docs`, .py comment frontmatter in `doc_meta`, and fix dataclass init rendering ([#72](https://github.com/AnswerDotAI/pyskills/issues/72))


## 0.0.41

### New Features

- Add summary, body, and marker fallbacks to `pkg_llms` and `update_llms_txt` when skill.py is absent ([#71](https://github.com/AnswerDotAI/pyskills/issues/71))


## 0.0.40

### New Features

- Add pyskills.docs for `docs_tree`, sidebar, and shortcode expansion; support nested sections and `_modidx` fallback ([#70](https://github.com/AnswerDotAI/pyskills/issues/70))


## 0.0.39

### New Features

- Use pkgutil.`iter_modules` in `pkg_mods` to discover compiled extensions and drop private-submodule re-export heuristics ([#69](https://github.com/AnswerDotAI/pyskills/issues/69))


## 0.0.38

### New Features

- Add `mod_md` and `has_public_api`, support private submodule re-exports, and return changed paths from `update_llms_txt` ([#68](https://github.com/AnswerDotAI/pyskills/issues/68))


## 0.0.37

### New Features

- Add pyskills.llms (pyskills-llms) to generate llms.txt from skill.py and support `__docs__` cross-references in doc() ([#67](https://github.com/AnswerDotAI/pyskills/issues/67))
- Return sorted Pyskills dict with line-per-entry repr from `list_pyskills` and update skill discovery rules ([#66](https://github.com/AnswerDotAI/pyskills/issues/66))


## 0.0.36

### New Features

- Return FullString from doc() so complete documentation is retained during compaction ([#63](https://github.com/AnswerDotAI/pyskills/issues/63))


## 0.0.35

### New Features

- Add `info_md` to render IPython ?/?? output as Markdown with signature, docstring, source, file/line and type ([#62](https://github.com/AnswerDotAI/pyskills/issues/62))


## 0.0.34

### New Features

- Extend `__pyskill_sigs__` elision to instances and dynamic `__getattr__` names ([#61](https://github.com/AnswerDotAI/pyskills/issues/61))


## 0.0.33

### New Features

- Rename folder-local skills directory from PYSKILLs to `_pyskills` ([#60](https://github.com/AnswerDotAI/pyskills/issues/60))


## 0.0.32

### Bugs Squashed

- xdir: list SimpleNamespace attrs directly and skip submodule scan when source is unavailable ([#59](https://github.com/AnswerDotAI/pyskills/issues/59))


## 0.0.31

### New Features

- Add `find_spec_noimport` for parent-free module lookup, use it in `ep_desc`, allow None `ok_dests` in `chk_dest` ([#58](https://github.com/AnswerDotAI/pyskills/issues/58))


## 0.0.30

### New Features

- Add folder-local PYSKILLs discovery via `enable_local_skills`; improve doc/xdir rendering of classes, instances and dynamic APIs ([#57](https://github.com/AnswerDotAI/pyskills/issues/57))


## 0.0.29

### New Features

- Remove doc keys: `doc_owner`, `doc_key`, and the `# doced:` lines ([#56](https://github.com/AnswerDotAI/pyskills/pull/56)), thanks to [@jph00](https://github.com/jph00)


## 0.0.28

### New Features

- Add `doc_owner` for instances documented by their class ([#55](https://github.com/AnswerDotAI/pyskills/pull/55)), thanks to [@jph00](https://github.com/jph00)
- Add command-line access to pyskills documentation ([#54](https://github.com/AnswerDotAI/pyskills/pull/54)), thanks to [@jph00](https://github.com/jph00)
- xdir: plain instances now list their class public API, via new `_dynamic` helper for detecting custom `__dir__` ([#52](https://github.com/AnswerDotAI/pyskills/issues/52))
- Use `signature_ex` instead of inspect.signature so params defaulting to Parameter.empty render correctly ([#51](https://github.com/AnswerDotAI/pyskills/issues/51))
- Fix xdir to detect inherited `__dir__` via MRO ([#50](https://github.com/AnswerDotAI/pyskills/issues/50))
- Make doc and `doc_key` degrade gracefully when source is unreadable (e.g. stale kernel) instead of raising ([#49](https://github.com/AnswerDotAI/pyskills/issues/49))
- Add `doc_key`: emit 4-hex proof-of-sight keys in doc() and complete overview lines for doced() declarations ([#48](https://github.com/AnswerDotAI/pyskills/issues/48))


## 0.0.27

### New Features

- Add `all` param to `doc()` for revealing elided symbols; truncate long MRO bases; expand module docstrings ([#47](https://github.com/AnswerDotAI/pyskills/issues/47))


## 0.0.25

- Skill updates


## 0.0.24

### New Features

- Add `q` regex filter param to `xdir` for case-insensitive name search; note `doc()` returns PrettyString in skill docs ([#46](https://github.com/AnswerDotAI/pyskills/issues/46))


## 0.0.23

### New Features

- Add shared param groups to doc() so repeated parameters collapse into `**group` with a single shared-params section ([#45](https://github.com/AnswerDotAI/pyskills/issues/45))
- Remove edit and ipynb modules, now provided by fastcore.tools and llmsurgery.dlgskill ([#44](https://github.com/AnswerDotAI/pyskills/issues/44))


## 0.0.22

### Bugs Squashed

- Fix `split_cell`/`merge_cells` to only clear outputs on code cells, preventing invalid nbformat ([#43](https://github.com/AnswerDotAI/pyskills/issues/43))


## 0.0.21

### New Features

- Add `set_nb` default-notebook pattern, `%%add_cell` magic, split/merge cells, and `find_cells` summary mode; move fname to trailing kwarg across all ipynb functions ([#41](https://github.com/AnswerDotAI/pyskills/issues/41))


## 0.0.20

### New Features

- Allow `find_cells` header sections without leading hashes ([#39](https://github.com/AnswerDotAI/pyskills/issues/39))
- Add `_elided` marker to module overview lines and expand `~` in ipynb cell tools ([#38](https://github.com/AnswerDotAI/pyskills/issues/38))
- Add multi-object `doc()` support and return PrettyString from edit/ipynb functions ([#37](https://github.com/AnswerDotAI/pyskills/issues/37))


## 0.0.19

### New Features

- Add ast-grep structural replacement (`ast_replace`/`ast_file`/`ast_cell`/`ast_cells`) and `python_cell`/`python_cells` for syntax-tree-aware source transforms ([#36](https://github.com/AnswerDotAI/pyskills/issues/36))


## 0.0.18

### New Features

- Refactor line-range APIs: make `replace_lines`/`str_replace` default to whole-file scope, require explicit bounds for `del_lines`, and consolidate `_norm_lines` helper ([#35](https://github.com/AnswerDotAI/pyskills/issues/35))


## 0.0.17

### New Features

- Add `__allow__` protocol, callable instance support, and audit event to `allow()` ([#34](https://github.com/AnswerDotAI/pyskills/issues/34))
- Add `view_cells` for displaying multiple cells at once; wrap `view_nb` and `find_cells` output in `PrettyString` ([#33](https://github.com/AnswerDotAI/pyskills/issues/33))


## 0.0.16

### New Features

- Add `create_notebook`, improve `str_replace` errors with context, default `find_cells` context to 1 ([#32](https://github.com/AnswerDotAI/pyskills/issues/32))


## 0.0.15

### New Features

- Add `use_regex` mode to `str_replace`/`strs_replace` ([#31](https://github.com/AnswerDotAI/pyskills/issues/31))


## 0.0.14

### New Features

- Add `find_cells` to ipynb skill with header/section/search filtering, and `view_cell`/`view_nb` truncation and range options ([#30](https://github.com/AnswerDotAI/pyskills/issues/30))


## 0.0.13

### New Features

- Add cell copy/cut/paste and `only_errors` `view_nb` ([#29](https://github.com/AnswerDotAI/pyskills/issues/29))
- Add `summary_nb` for one-line-per-cell notebook overview ([#28](https://github.com/AnswerDotAI/pyskills/issues/28))


## 0.0.12

### New Features

- Add `add_cell` and `del_cells` notebook editing functions ([#27](https://github.com/AnswerDotAI/pyskills/issues/27))


## 0.0.11

### New Features

- Remove pyskills.files module and simplify edit/ipynb docstrings ([#26](https://github.com/AnswerDotAI/pyskills/issues/26))
- clamp `file_view` endline ([#23](https://github.com/AnswerDotAI/pyskills/issues/23))


## 0.0.10

### New Features

- Use PrettyString ([#21](https://github.com/AnswerDotAI/pyskills/issues/21))
- Add `fmt_sig` helper to strip module names from signature annotations ([#20](https://github.com/AnswerDotAI/pyskills/issues/20))
- Split file search/create/view into new pyskills.files module ([#17](https://github.com/AnswerDotAI/pyskills/issues/17))
- resolve symbol strings in xdir, doc, and docfind ([#15](https://github.com/AnswerDotAI/pyskills/pull/15)), thanks to [@ncoop57](https://github.com/ncoop57)
- Split out ipynb; remove unneeded async ([#14](https://github.com/AnswerDotAI/pyskills/issues/14))


## 0.0.9

### New Features

- Wrap allowed callables with fastaudit.core.`track_call` in `allow` ([#13](https://github.com/AnswerDotAI/pyskills/issues/13))
- Refactor AllowPolicy to accept data dict instead of `ok_dests` parameter ([#12](https://github.com/AnswerDotAI/pyskills/issues/12))
- Support per-callable allow policies in dict form and resolve module via `__globals__` ([#11](https://github.com/AnswerDotAI/pyskills/issues/11))


## 0.0.8

### Bugs Squashed

- Currently `_doc_module` hardcodes function def which loses sync/async info and causes AI to not await an async function
- Added missing `shutil` import
- Removed export marker from the first note msg in `edit` dialog which was causing it to appear twice in the docstring


## 0.0.7

### New Features

- Harden `ep_desc` against import errors and filter None entries from `list_pyskills` ([#8](https://github.com/AnswerDotAI/pyskills/issues/8))

### Bugs Squashed

- fix `chk_dest` expand user ([#7](https://github.com/AnswerDotAI/pyskills/pull/7)), thanks to [@KeremTurgutlu](https://github.com/KeremTurgutlu)


## 0.0.6

### New Features

- Add pyskills.edit ([#6](https://github.com/AnswerDotAI/pyskills/issues/6))
- Improve `ensure_pyskills_dir` to try all site-packages paths with permission fallback ([#5](https://github.com/AnswerDotAI/pyskills/issues/5))


## 0.0.4

### New Features

- Add `can_render` check to doc() ([#4](https://github.com/AnswerDotAI/pyskills/issues/4))


## 0.0.3

### New Features

- Add xdir() and docfind() functions, refactor doc() and `_doc_module`() for improved module/class/instance inspection with submodule support ([#3](https://github.com/AnswerDotAI/pyskills/issues/3))


## 0.0.2

### New Features

- Add support for class method resolution in `allow()` via `__objclass__` and `__qualname__` ([#2](https://github.com/AnswerDotAI/pyskills/issues/2))


## 0.0.1

- init release
