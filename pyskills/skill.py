r"""Python packages register tool modules as pyskills. `list_pyskills()` lists installed skills and one-line descriptions without imports. Import normally, then read `doc(module)`.

### Finding skills

- baseline: run startup `doc()` calls and `list_pyskills()` not in full in context (summary doesn't count)
- task skills/modules: MUST `doc()` matching `list_pyskills()` entries (writing, review, style guides too) before first related task; skip while in full in context; if several fit, `doc()` each    /descriptions may omit inputs
- load: normally `from <module> import *` (`__all__` is the API); `_pyskills/` in opening folder or ancestor: listed/imported where host exposes it (cwd changes don't move scope); discovery grants no tool permissions
- prefer `exhash.skill` for text editing where installed; creating/registering a skill: `doc(pyskills.createskill)`

### Reading docs

- MUST `doc()` each function, class, method, or magic in full before first use unless in full in context (reread when out of view, overviews too; restart alone: no reason; any module)
- order: module → class/namespace → callables; batch `doc(a, b)`; generated/bound API: instance then op (`doc(page)`, `doc(page.goto)`)    /class lacks bound ops/defaults
- property: `doc()` on class unevaluated; magic: its implementing function (named in skill docs); overview row ending `…`: notes omitted, else full doc (`...` in body = placeholder); `**name` (not `**kwargs`): shared params under `## shared params:`, pass as keywords
- too big for `doc()`: `xdir`, then `doc()` match; signature/docstring/source: `info_md`, not `inspect.getsource`, `inspect.signature`, `?`, `??`

### Using results

- before post-processing output or converting args (`split`, slices, `str()`, `expanduser()`, path joins): check `doc()` for a param or function doing it; missing/undocumented: tell user, propose extending module, no ad hoc workaround
- bare results, not `print()`    /keeps custom display; reads better reformatted: fix repr or tell user
- summarize docs/results unless user needs all
"""

# inspect is unused - imported to show that non-owned submodules aren't listed in doc/xdir
import pyskills.createskill, inspect # chkstyle: ignore

class SkillTestClass(str):
    """Some class.
    More info about it."""
    def __init__(self): ...

    def f(
        self,
        x:int=0 # the input
    )->str: # the output
        "A test method"

    @property
    def g(self)->str: "A test prop"

    def _g(): "ignore me"

def skill_test_func(
    x:int=0 # the input
)->str: # the output
    "A test function"
    return f"You call me with the arg: {x}"

async def async_skill_test_func(
    x:int=0 # the input
)->str: # the output
    "A test function"
    return f"You call me with the arg: {x}"
