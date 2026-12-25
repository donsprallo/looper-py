# The profile and the findings

Three more things a test can ask of a simulation, all about the firmware as a
whole and not about one window of a run: **where the time goes** (the profile),
**what the analysis of the code found** (the findings, looper Pro), and **what
the code is made of** (the Architect's views, looper Pro).

## The profile

The server weaves the firmware and the device model with instrumentation when
`looper.toml` says `profile = true`, and ranks what it measured.
`simulation.profile()` reads that ranking since the measurements were last
cleared:

```python
def test_the_median_is_not_the_heaviest_function(simulation):
    simulation.clear_measurements()          # profile one phase alone
    simulation.advance(5.0)

    profile = simulation.profile()
    assert profile.is_profiling              # without it every figure is zero
    heaviest = profile.heaviest("firmware")
    assert heaviest.name != "sort", heaviest
```

| Member | Gives |
| --- | --- |
| `profile.functions` | every measured function, as `ProfileEntry` |
| `profile.heaviest_first(origin=None)` | the functions by the time spent in themselves, heaviest first |
| `profile.heaviest(origin=None)` | the first of them, or `None` when nothing was measured |
| `profile.entry(name)` | one function's measurement, or `None` |
| `profile.is_profiling` | whether the build is woven at all |
| `profile.note` | what the server says, including why it is empty |

A `ProfileEntry` has the function's `name` and `origin` (`firmware`, `device
model`, `adapter`, `component`, `runtime` or `library`), its `calls`, the
`self_nanoseconds` and `total_nanoseconds`, and where it is written
(`source_path`, `line`). The ranking is by **self time**, because the total time
of `main` would always win.

```{important}
A profile measured on the host does not say how long anything takes on the
target. What carries over is the **ranking**: the function that is heaviest here
is, in a build of the same code, very likely heaviest there. A test therefore
asks about the order, never about nanoseconds.
```

As an expectation, over one window:

```python
check = simulation.expect()
check.profile().heaviest_is("sort", origin="firmware")
report = check.evaluate(for_seconds=5.0)
assert report, report.summary
```

```text
ok    the firmware profile: expected sort the heaviest, saw sort the heaviest, 25901234 ns in itself
```

Only a window with such an expectation reads the profile, because ranking it
takes the server a while.

## The findings (looper Pro)

The **Architect** of looper reads the firmware's code, not a run: layers and
what uses what, cycles, functions grown past a limit, uses of `malloc`.
`simulation.findings()` reads what it found, and a test says which findings may
be there -- typically none that the project's baseline does not already accept:

```python
def test_no_new_architecture_findings(simulation):
    findings = simulation.findings()           # waits up to 60 s for every file to be read
    assert findings.is_complete, findings.note
    assert not findings.new(), [one.title for one in findings.new()]
```

`findings(wait_seconds=60.0)` waits until the analysis has read every file,
because some findings -- a function that could be static, one never named --
are only looked for then; `is_complete` says whether it got that far.

| Member | Gives |
| --- | --- |
| `findings.findings` | every `Finding` |
| `findings.of_kind(kind)` | the findings of one kind, such as `"rule violation"` or `"cycle"` |
| `findings.new()` | the findings the baseline does not hold: what `looper-srv audit --architecture` fails on |
| `findings.between(from_module, to_module)` | the findings about one module using another |
| `findings.fixed` | keys the baseline accepts that are no longer found |

A `Finding` has its `key` (kind and subject, stable across edits: what a baseline
accepts), `kind`, `severity` (`good`, `noticeable` or `critical`), a one-line
`title`, an `explanation`, the `modules` and `dependencies` it is about, the
`function` if it is about one, and its `state` against the baseline: `new`,
`known` or `accepted` (`is_new`, `is_accepted`), with a `note`.

```python
violations = simulation.findings().of_kind("rule violation")
assert [one.modules for one in violations] == [("app/app", "hal/pins")]
assert violations[0].severity == "critical"
```

The server has to analyse the project's code: it does when `looper-srv run` or
`looper-srv inspect` was started from a `looper.toml` whose sources it can read;
otherwise `findings()` raises `SimulationRefusedError`.

## What the code is made of (looper Pro)

`simulation.architect` reads the same analysis from the other side: the contexts
the code runs in, the stack each can need, its functions and its state machines.
Each call waits like `findings()` until every file is read (`wait_seconds=60.0`),
and what comes back says so in `is_complete`.

### Contexts and what they share

```python
contexts = simulation.architect.contexts()

producer = contexts.context("task/producer")
assert producer.root_function == "producer"

count = contexts.shared_variable("shared_count")
assert count.context_ids == ("task/producer", "task/consumer")
assert not count.finding_keys, "shared without a lock"
```

A context's id is `main`, `startup`, `isr/<source>` or `task/<name>`. A shared
variable lists every place that touches it (`accesses`, with `is_locked`), and
`finding_keys` leads to what is wrong with it in `simulation.findings()`.

### The stack each context can need

```python
bound = simulation.architect.stack("task/producer").of("task/producer")

assert bound.is_bounded, bound.unbounded_text
assert bound.worst_bytes <= 512, " > ".join(frame.function for frame in bound.worst_path)
```

This is the deepest path through the code, also when no run ever took it; the
expectation `check.stack()` sees only what ran. The path comes with the context
`stack()` names, the main loop without a name. The bytes are those of the
compiler `frames_text` tells: this computer's, unless the project gives the
target's `.su` files, and then `host_hint` is empty.

### Functions and their measures

```python
functions = simulation.architect.functions()

deep = [one.name for one in functions.functions if one.measure("nesting").value > 4]
assert deep == []
```

Each measure has its `value`, the `severity` by the project's limits and an
`explanation`. The keys are `cognitive`, `nesting`, `statements`, `mccabe`,
`parameters`, `code lines`, `goto` and `returns`, among others.

### State machines

```python
def test_the_button_leads_from_slow_to_fast(simulation):
    simulation.architect.follow("blinky::BlinkController.state_")
    simulation.toggle_pin(simulation.pin("BUTTON_MODE").pin_id)
    simulation.advance(0.1)

    machine = simulation.architect.state_machine("blinky::BlinkController.state_")
    assert machine.current == "fast"
    assert machine.reached == ("slow", "fast")
    assert machine.leads("alarm", "cooldown")      # in the code, whether it ran or not
```

A machine is named by the variable that holds its state. `states`,
`transitions`, `initial` and `leads(source, target)` come from the code alone;
`current`, `reached` and a transition's `count` need `follow(name)` first and
begin at that moment. When several objects hold a machine, name one:
`follow(name, instance="left.state_")`.

### The modules a run used

A module can be linked into the firmware and never be used, because something
beside it does its work. `expect_used` says so after a scenario:

```python
with looper.run("looper.toml", virtual=True, counting=True) as simulation:
    simulation.advance(2.0)
    simulation.expect_used("general-nvm-storage")

    usage = simulation.architect.module_usage()    # every module, those that never ran first
    assert usage.unused == ()
```

It passes when at least one public function of the module ran since the counts
began, and otherwise fails with the server's sentence. A module is named by its
path from the source root, by a part of it, or as a layer: `"layer:bsp"`. A name
that means no module raises `SimulationRefusedError`, so that a misspelt one does
not read like an unused module. The calls are those of the counting build; without
`counting=True` the expectation fails and says how to get it.

### A licence

The Architect is looper Pro. A server without a licence that unlocks it refuses
the call, and the library raises **`looper.ProFeatureLockedError`**, a kind of
`SimulationRefusedError` (so code that handles refusals handles this too) with
its own type so that a test or a pipeline can tell a missing licence from a
firmware that said no. The message is the server's sentence: *The Architect is
part of looper Pro - no licence found (looked in ...)*.

```python
import pytest
import looper


def test_the_architecture(simulation):
    try:
        findings = simulation.findings()
    except looper.ProFeatureLockedError as error:
        pytest.skip(str(error))
    assert not findings.new()
```

`simulation.description.edition` is `"pro"` or `"free"`,
`simulation.description.licence_note` says why it is free, or that the licence ran
out, and `simulation.description.pro_parts` names the parts of looper Pro the
licence unlocks now; read them to decide before asking:

```python
def test_the_architecture(simulation):
    if "architecture" not in simulation.description.pro_parts:
        pytest.skip(simulation.description.licence_note or "no licence for the Architect")
    assert not simulation.findings().new()
```

A licence may unlock all of Pro or only some parts. Each part has a name, and
each locked call raises `ProFeatureLockedError` with the server's sentence for it:

| Name | Part | Raised by | Sentence |
| --- | --- | --- | --- |
| `architecture` | the Architect | `findings()`, the calls of `simulation.architect` | *The Architect is part of looper Pro - why.* |
| `bootloader` | images, boot chains, the OTP, the power cut | the calls of the [bootloader guide](bootloader.md) | *Bootloader and boot chains is part of looper Pro - why.* |
| `run-findings` | findings of interrupts and DMA, the race mode | `check.interrupt()`, `check.interrupts()`, `check.dma()`, `check.run_findings()`, `simulation.race()` | *Run findings is part of looper Pro - why.* |
| `scenarios` | Bus reply, message fields, Inject fault, Sequence, pytest export | `switch_chain(group, True)` for a group that holds one, `export_chain()` | *Scenarios is part of looper Pro - why.* |

*why* is *no licence found (looked in …)*, *the licence of … does not include it*
or *the licence of … ran out on …*. A chain group with a locked part is refused
with *The group … cannot be switched on: it holds …* and then that sentence. Measures of a single function -- the
`profile()` above -- stay free.

**In CI** the licence is a secret. Put the text of the licence file into it and
hand it over in `LOOPER_LICENSE`, which takes a path or the file's content:

```yaml
- name: Run the tests
  env:
    LOOPER_SRV: ../looper-srv/target/release/looper-srv
    LOOPER_LICENSE: ${{ secrets.LOOPER_LICENSE }}
  run: uv run pytest
```

looper-srv reads the licence when it starts, and again at every restart of the
simulation. A licence that ran out still works for 14 days with a note, then
its parts are locked again. Where looper looks for a licence, in what order,
is in {learn}`looper Pro and the licence <licence.html>`.
The `looper-srv audit --architecture` command does the same check in a build
step, with exit code 3 for a missing licence and 1 for a finding.
