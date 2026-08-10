"""ops — the skipped-bodies-still-resolve lint, and the defect class it polices.

`[L9] [ASCEND]` (`BOUNDARY.log` line 60) found six `inheritance/l9` rows passing
the engine to their scorers under the bare name **`l8`**, carried over unrenamed
from `inheritance/l8`, whose local for the engine under test *is* `l8`. Thirteen
loads named nothing at all, and every one of the six raised `NameError` the
moment an engine existed.

`ops/l9/t_l9_emission.py::trial_the_inheritance_battery_binds_only_the_engine_under_test`
already makes **that** defect un-returnable, in **that** file, for **that** name.
This file is the other half, and the [L9] [ASCEND] entry asked for it in as many
words — *"a future ladder should validate the INHERITANCE battery against a mock
at its own Stage B"*. That recommendation is about a mock and this is not one; it
is the cheaper half of the same insight, available every session and needing no
engine at all.

## The class, stated once

**An engine-gated skip hides a name-resolution error until an engine exists.**

A trial whose first line is `_engine()` raises `SkipTrial` before its body runs.
Python resolves names at execution, so a body that never executes is a body
whose names have never been checked — and the standing Stage-B checkpoint
*humility green + ascension skipped* reports `SKIPPED-BY-DESIGN` for a trial that
would raise `NameError` the instant it were asked to do anything. `STAGE-B.md §9`
recorded that `inheritance/l9` *"is engine-gated and costs nothing until Stage
C"*; it cost nothing and it also proved nothing.

The lint is what a skipped body still has to satisfy: **every name it loads is
bound by something.** That is a property of the source, so it holds a session
before any engine exists, which is precisely where the defect was invisible.

## What is asserted, and what is deliberately not

This is a **name-resolution** check and nothing more. It does not type, does not
execute, does not import the swept modules, and says nothing about whether a
trial is right — a body that loads only bound names can still assert the wrong
number. What it removes is one specific way for a battery to be *not executable*
while reporting as skipped.

Its silence is only worth something if the analysis is sound, so the
preconditions that would make it unsound are asserted rather than assumed
(`trial_the_analysis_is_sound_...`): a star import, an `exec`/`eval` writing into
a namespace, or a module-level `__getattr__` would each let a name resolve at run
time that this reading cannot see, and any of them turns that trial red rather
than turning this one quietly vacuous.

And the lint is **exhibited rather than argued**, in `R4` clause 5's shape: the
third trial reconstructs the historical defect as a source string, requires the
reading to find it, requires the repaired shape to be clean, and does it on a
fixture — never by mutating a file on disk.

## Scope

Exactly the files `run.py` discovers — every non-`_` `*.py` under
`run.TRIAL_CLASSES`, the class list read from `run.py` itself so it cannot drift
here. Shared `_`-prefixed helpers are outside the sweep because they are
*imported*, so a bad name in one surfaces on the next suite run without any
engine; the hiding this file is about is a property of a body that is discovered,
skipped, and never run.

Nothing here gates a score, declares a gate constant, or touches a frozen
artifact.
"""

import ast
import builtins
import os

from _harness import require, require_equal

import run as _run

_TRIALS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ROOT = os.path.dirname(_TRIALS)

#: The names a body may load without binding them itself. `__builtins__` and the
#: module dunders are supplied by the import machinery, not by the source.
_SUPPLIED = frozenset(dir(builtins)) | {
    "__file__", "__name__", "__doc__", "__package__", "__spec__",
    "__loader__", "__builtins__",
}

#: The file the Stage-C defect lived in. Pinned so a later narrowing of the
#: sweep cannot make this lint vacuous without saying so.
_ANCHOR = os.path.join(_TRIALS, "inheritance", "l9", "t_inheritance.py")


# ---- the reading ------------------------------------------------------------
#
# Python's scoping rule is function-wide, not statement-ordered: a name assigned
# anywhere in a function is local everywhere in it. So collecting every binding a
# scope makes and then checking loads against the collected set is the language's
# own rule and not an approximation of it — which is why an unresolved name here
# is a real `NameError` and not a suspicion.


def _bound_by_target(node, out):
    """Add the names an assignment target binds. Attribute/subscript bind none."""
    if isinstance(node, ast.Name):
        out.add(node.id)
    elif isinstance(node, (ast.Tuple, ast.List)):
        for element in node.elts:
            _bound_by_target(element, out)
    elif isinstance(node, ast.Starred):
        _bound_by_target(node.value, out)


class _Scope(object):
    """One lexical scope: what it binds, and what encloses it."""

    def __init__(self, parent, kind):
        self.parent = parent
        self.kind = kind            # "module" | "function" | "class"
        self.bindings = set()

    def visible(self):
        """Every name a load in this scope may resolve to.

        A class body sees its own bindings and the module's; a function nested
        inside a class body does NOT see the class's, which is why `first`
        gates only the immediately-enclosing class scope.
        """
        names = set(_SUPPLIED) | self.bindings
        enclosing, first = self.parent, True
        while enclosing is not None:
            if enclosing.kind != "class" or first:
                names |= enclosing.bindings
            enclosing, first = enclosing.parent, False
        return names


def _collect(body, scope):
    """Record every binding `body` makes in `scope`, nested scopes included.

    Nested scopes are walked because a `def` or a `class` binds ITS OWN NAME in
    the enclosing scope; the nested body's other bindings land in the nested
    scope and are collected again there, which costs a little and cannot be
    wrong in the unsafe direction.
    """
    for statement in body:
        for node in ast.walk(statement):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                                 ast.ClassDef)):
                scope.bindings.add(node.name)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    scope.bindings.add(alias.asname or alias.name.split(".")[0])
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    _bound_by_target(target, scope.bindings)
            elif isinstance(node, (ast.AugAssign, ast.AnnAssign)):
                _bound_by_target(node.target, scope.bindings)
            elif isinstance(node, (ast.For, ast.AsyncFor)):
                _bound_by_target(node.target, scope.bindings)
            elif isinstance(node, ast.NamedExpr):
                _bound_by_target(node.target, scope.bindings)
            elif isinstance(node, ast.withitem):
                if node.optional_vars is not None:
                    _bound_by_target(node.optional_vars, scope.bindings)
            elif isinstance(node, ast.ExceptHandler):
                if node.name:
                    scope.bindings.add(node.name)
            elif isinstance(node, (ast.Global, ast.Nonlocal)):
                scope.bindings.update(node.names)
            elif isinstance(node, ast.comprehension):
                _bound_by_target(node.target, scope.bindings)


def _arg_names(arguments, out):
    for arg in (list(arguments.posonlyargs) + list(arguments.args)
                + list(arguments.kwonlyargs)):
        out.add(arg.arg)
    if arguments.vararg:
        out.add(arguments.vararg.arg)
    if arguments.kwarg:
        out.add(arguments.kwarg.arg)


def unresolved_names(source, filename="<fixture>"):
    """Return `[(lineno, name), …]` for every Load this source cannot resolve.

    The whole reading, in one entry point, so the sweep and the exhibition below
    run the SAME code over a real file and over a fixture.
    """
    tree = ast.parse(source, filename=filename)
    module = _Scope(None, "module")
    _collect(tree.body, module)
    found = []

    def walk(node, scope):
        loads = []

        def descend(current):
            for child in ast.iter_child_nodes(current):
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    inner = _Scope(scope, "function")
                    _arg_names(child.args, inner.bindings)
                    _collect(child.body, inner)
                    walk(child, inner)
                    # Decorators and defaults evaluate in the ENCLOSING scope.
                    for decorator in child.decorator_list:
                        descend(decorator)
                    defaults = list(child.args.defaults) + [
                        d for d in child.args.kw_defaults if d is not None]
                    for default in defaults:
                        descend(default)
                elif isinstance(child, ast.ClassDef):
                    inner = _Scope(scope, "class")
                    _collect(child.body, inner)
                    walk(child, inner)
                    for decorator in child.decorator_list:
                        descend(decorator)
                    for base in child.bases:
                        descend(base)
                elif isinstance(child, ast.Lambda):
                    inner = _Scope(scope, "function")
                    _arg_names(child.args, inner.bindings)
                    walk(child, inner)
                elif isinstance(child, (ast.ListComp, ast.SetComp,
                                        ast.DictComp, ast.GeneratorExp)):
                    inner = _Scope(scope, "function")
                    for generator in child.generators:
                        _bound_by_target(generator.target, inner.bindings)
                    walk(child, inner)
                else:
                    if isinstance(child, ast.Name) and \
                            isinstance(child.ctx, ast.Load):
                        loads.append(child)
                    descend(child)

        descend(node)
        visible = scope.visible()
        for name in loads:
            if name.id not in visible:
                found.append((name.lineno, name.id))

    walk(tree, module)
    return sorted(found)


def swept_files():
    """Exactly what `run.py` discovers, with its own class list."""
    paths = []
    for klass in _run.TRIAL_CLASSES:
        klass_dir = os.path.join(_TRIALS, klass)
        if not os.path.isdir(klass_dir):
            continue
        for dirpath, _dirs, filenames in os.walk(klass_dir):
            for fname in filenames:
                if not fname.endswith(".py") or fname.startswith("_"):
                    continue
                paths.append(os.path.join(dirpath, fname))
    return sorted(paths)


# ---- the trials -------------------------------------------------------------


def trial_every_trial_body_resolves_every_name_it_loads():
    """The sweep. A skipped body is still a body, and its names still have to exist.

    This is the `[L9]` Stage-C defect's whole class rather than its one instance:
    six trials reported `SKIPPED-BY-DESIGN` while carrying a name bound nowhere,
    and nothing in the suite could tell the difference between *not run* and *not
    runnable*. After this, it can.
    """
    files = swept_files()
    require(files, "the sweep found no trial files at all — run.TRIAL_CLASSES "
                   "resolved to nothing, and a lint over an empty set is not a "
                   "lint")

    offences = []
    for path in files:
        with open(path, "r", encoding="utf-8") as handle:
            source = handle.read()
        for lineno, name in unresolved_names(source, filename=path):
            offences.append("%s:%d loads `%s`"
                            % (os.path.relpath(path, _ROOT), lineno, name))

    require_equal(offences, [],
                  "these trial sources load names that nothing binds. Each is a "
                  "NameError waiting for the first execution that reaches it, "
                  "and an engine-gated skip is exactly what postpones that "
                  "execution (BOUNDARY.log line 60)")


def trial_the_sweep_is_not_vacuous_and_covers_the_file_the_defect_lived_in():
    """A lint whose denominator quietly shrank is worse than no lint.

    Two properties, both cheap: the file the Stage-C defect was found in is in
    the swept set, and every trial class `run.py` runs contributes at least one
    swept file. A later session that narrowed the sweep to make something pass
    turns this red rather than leaving a clean report over nothing.
    """
    files = set(swept_files())
    require(_ANCHOR in files,
            "inheritance/l9/t_inheritance.py — the file the thirteen unbound "
            "`l8` loads lived in — is not in the swept set: %s"
            % os.path.relpath(_ANCHOR, _ROOT))

    missing = []
    for klass in _run.TRIAL_CLASSES:
        klass_dir = os.path.join(_TRIALS, klass)
        if not any(path.startswith(klass_dir + os.sep) for path in files):
            missing.append(klass)
    require_equal(missing, [],
                  "trial classes run.py runs but this sweep does not reach")


def trial_the_analysis_is_sound_no_star_import_and_no_dynamic_namespace():
    """The preconditions under which the sweep's silence means anything.

    Three constructs would let a name resolve at run time that a reading of the
    source cannot see, and each would turn the sweep from *clean* into
    *uninformative* without changing its output by one line. So they are
    asserted absent rather than assumed absent: `from x import *`, an `exec` or
    `eval` call, and a module-level `__getattr__`.

    None is forbidden by anything; if a later session needs one, this trial is
    where it says so, and the sweep's claim is narrowed in the same commit.
    """
    star, dynamic, module_getattr = [], [], []
    for path in swept_files():
        rel = os.path.relpath(path, _ROOT)
        with open(path, "r", encoding="utf-8") as handle:
            tree = ast.parse(handle.read(), filename=path)
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                if any(alias.name == "*" for alias in node.names):
                    star.append("%s:%d" % (rel, node.lineno))
            elif isinstance(node, ast.Call) and \
                    isinstance(node.func, ast.Name) and \
                    node.func.id in ("exec", "eval"):
                dynamic.append("%s:%d %s" % (rel, node.lineno, node.func.id))
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and \
                    node.name == "__getattr__":
                module_getattr.append("%s:%d" % (rel, node.lineno))

    require_equal(star, [], "a star import puts names in a namespace this "
                            "reading cannot enumerate")
    require_equal(dynamic, [], "an exec/eval can bind a name this reading "
                               "cannot see")
    require_equal(module_getattr, [], "a module-level __getattr__ resolves "
                                      "names this reading cannot see")


def trial_the_lint_catches_the_defect_it_was_written_for():
    """Exhibited on a fixture, in `R4` clause 5's shape — and in BOTH directions.

    The defect's exact shape: a body that binds the engine under test to `l9`
    and then hands `l8` to a scorer, `l8` being the name the file this one was
    copied from used. The repaired shape differs by one token. The reading has
    to separate them, and no file on disk is touched to show it.
    """
    broken = (
        "from _harness import require_equal\n"
        "import _l9score\n"
        "\n"
        "\n"
        "def _engine():\n"
        "    from adapters import l9\n"
        "    return l9\n"
        "\n"
        "\n"
        "def trial_layer_2_in_budget_at_cap_9():\n"
        "    l9 = _engine()\n"
        "    state = l9.empty()\n"
        "    require_equal(_l9score.score(l8, state), 1000)\n"
    )
    repaired = broken.replace("_l9score.score(l8, state)",
                              "_l9score.score(l9, state)")

    found = unresolved_names(broken)
    require_equal([name for _lineno, name in found], ["l8"],
                  "the reading missed the Stage-C defect's own shape")
    require_equal([lineno for lineno, _name in found], [13],
                  "the reading found the defect at the wrong line")

    require_equal(unresolved_names(repaired), [],
                  "the reading reports the REPAIRED shape as broken, so it "
                  "would go red on a correct file — a lint that cannot be "
                  "satisfied is not a lint")


def trial_the_reading_does_not_flag_the_shapes_python_really_binds():
    """The other direction of the same obligation: no false positive, exhibited.

    Every binding form this repository's trials actually use, in one fixture —
    comprehension targets, `with … as`, `except … as`, walrus, star-unpacking,
    a closure over an enclosing local, a `global` declaration, an import inside
    a function, a lambda parameter, and a default argument evaluated in the
    OUTER scope. If the reading flagged any of these, the sweep above would be
    green only by luck.
    """
    fixture = (
        "import os\n"
        "\n"
        "TOTAL = 0\n"
        "\n"
        "\n"
        "def outer(rows, sep=os.sep):\n"
        "    global TOTAL\n"
        "    import json\n"
        "    kept = [row for row in rows if row]\n"
        "    pairs = {key: value for key, value in kept}\n"
        "    if (size := len(kept)) > 0:\n"
        "        TOTAL = size\n"
        "    head, *tail = kept\n"
        "\n"
        "    def inner(item):\n"
        "        return json.dumps([item, head, tail, pairs, sep])\n"
        "\n"
        "    try:\n"
        "        with open('x') as handle:\n"
        "            handle.read()\n"
        "    except OSError as error:\n"
        "        return str(error)\n"
        "    return sorted(kept, key=lambda entry: inner(entry))\n"
        "\n"
        "\n"
        "class Holder(object):\n"
        "    WIDTH = 3\n"
        "    LABEL = 'w%d' % WIDTH\n"
        "\n"
        "    def render(self):\n"
        "        return self.LABEL\n"
    )
    require_equal(unresolved_names(fixture), [],
                  "the reading flags a binding form Python honours, so a green "
                  "sweep would prove nothing")
