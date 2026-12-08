# Reaching the firmware's variables

A real device lets you reach only what its interface offers. A simulation
lets you reach every global of the firmware: a configuration byte that no
published schema describes is, here, simply a variable. The server reads the
debug information of the build, so the test needs no decoder of its own.

## The catalogue

```python
with looper.run("looper.toml", virtual=True) as simulation:
    for variable in simulation.variables():
        print(variable.variable_id, variable.path, variable.display_type)
```

```text
7 config.gain uint 1 B
```

A variable is found by its `variable_id`, not by its path: two translation
units may each declare a static of one name. When the build cannot be read,
`variables()` refuses and the message says why.

A firmware of ordinary size lists tens of thousands of variables, so ask once
and keep the result.

## Watching and writing

Only a watched variable can be read or written. Watching one gives a `Watch`,
and the number to write and remove it by is its `channel_id`:

```python
gain = next(one for one in simulation.variables() if one.path == "config.gain")

watch = simulation.watch_variable(gain.variable_id)
simulation.write_variable(watch.channel_id, 3.0)
simulation.advance(0.1)

print(simulation.watches()[0].display_value)

simulation.remove_watch(watch.channel_id)
```

Every change -- watching, writing, removing -- is acknowledged by the
simulation. When it declines, the call raises `looper.SimulationRefusedError`
with its reason, for example for a variable that is not in the catalogue or a
watch that is not writable.

`Watch.value` is the number, `display_value` is the value written the way its
own type reads, and `range_text` says what the variable can hold, for example
`uint8, 0 to 255`. `is_writable` says whether the server takes a write at all.

## The number format of a watch

`display_value` follows a format, chosen when the watch begins or later. The
formats are `looper.WatchFormat`: `"natural"` (as the type reads: scaled, a
float to six digits; the default), `"decimal"` (the stored integer), `"hex"`
(`0x00F4` for a 16-bit variable), `"binary"` (`0b0000_1111_0100`) and `"char"`
(an 8-bit integer as a C character literal, `'A'`):

```python
watch = simulation.watch_variable(counter.variable_id, format="hex")
print(watch.display_value)                    # 0x00F4

watch = simulation.format_watch(watch.channel_id, "binary")
print(watch.display_value, watch.format)      # 0b0000_1111_0100 binary
print(watch.formats, watch.format_note)       # what is offered, and a hint
```

Hex, binary and char show the **stored** number, before the scaling, and a
negative one in two's complement of the variable's width. Only `display_value`
changes: `value`, `raw_value` and the samples stay numbers, and sampling is not
restarted. `Watch.formats` lists what the variable offers, natural first:
integers and enumerations all five (`"char"` only at exactly 8 bits), floats
and bools `"natural"` only. A format it does not offer raises
`looper.SimulationRefusedError` with the server's sentence, for example
`'char' needs an 8-bit integer; app.count is 16 bits. Choose hex instead.`

## The footprint on the target

`simulation.footprint()` reads what the firmware takes of the board from the
cross ELF that `[target] elf` of `looper.toml` names, and from the map and the
budgets beside it (the keys `map`, `budget` and `[target.regions]` are in
looper-docs' `looper.toml` reference). It is read afresh
on every call:

```python
footprint = simulation.footprint()
if not footprint.available:
    print(footprint.unavailable_text)         # says which key to set
else:
    ram = footprint.region("RAM")             # KeyError names the regions
    print(ram.used_text, ram.state, ram.is_within_budget)
    print(footprint.summary_text)
```

`Footprint` holds `elf_path`, `elf_text`, `source_text`, the `regions`, the
`sections`, the `files`, the `symbols` (largest first), `summary_text` and,
where the server can work it out, `stack_worst_case_bytes` and `stack_text`.
`Region.state` is `"none"`, `"ok"`, `"near"`, `"over"` or `"full"`. To fail a
build the day the firmware outgrows its budget, ask for it in a check:

```python
check = simulation.expect()
check.footprint().within_budget()             # every region
check.footprint().within_budget("RAM")        # or one
assert check.evaluate(for_seconds=0.1), "over budget"
```
