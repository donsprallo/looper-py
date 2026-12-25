# Does the firmware send the right Ethernet frames?

**The question.** The firmware logs its measurements in Ethernet frames, or
answers ARP. Do the frames go out, at their rate, with the right content?

**Why without a socket.** The frames of a firmware with an Ethernet driver are
recorded by the simulation, as the messages on a CAN bus are. A test reads them
there. It opens no port of the computer and needs no rights, and two simulations
that run at once never see each other's frames.

```{note}
The examples use the fixture `ethernet_node` of looper-docs. Every 10 ms it
sends a TECMP frame, EtherType `0x99FE`, with a counter in it, and it answers
ARP.
```

## Example: count the frames

```python
def test_the_values_are_logged(simulation):
    check = simulation.expect()
    check.ethernet().carried(ethertype=0x99FE, at_least=10)
    check.ethernet().nothing_refused()

    report = check.evaluate(for_seconds=0.105)
    assert report, report.summary
```

`ethernet()` is the only Ethernet bus of the firmware; where there are several,
`ethernet("ETH1")` names one.

## Example: look into them

```python
def test_no_frame_is_left_out(simulation):
    simulation.advance(0.105)

    frames = simulation.ethernet.frames(ethertype=0x99FE)

    counters = [int.from_bytes(frame.payload[2:4], "big") for frame in frames]
    assert counters == list(range(10))
```

## Example: send one

```python
from looper import EthernetFrame, mac_address

NODE, TESTER = bytes([192, 168, 0, 16]), bytes([192, 168, 0, 99])
TESTER_MAC = mac_address("02:00:00:00:00:99")


def test_arp_is_answered(simulation):
    question = bytes.fromhex("0001080006040001") + TESTER_MAC + TESTER + bytes(6) + NODE
    request = EthernetFrame(
        destination=b"\xff" * 6,
        source=TESTER_MAC,
        ethertype=0x0806,
        payload=question.ljust(46, b"\0"),
    )

    simulation.ethernet.inject(request)
    simulation.advance(0.002)

    asked, answered = simulation.ethernet.frames(ethertype=0x0806)
    assert answered.destination == TESTER_MAC
```

A frame arrives as it is written. A real network card fills a short one up to 60
bytes, and `ljust(46, ...)` does it here.

## When it fails

```text
FAIL  ETH0 0x99FE: expected at least 10 frames, saw 0, and 10 refused
```

The firmware sent ten frames and nobody took them: the link was down.

A firmware without an Ethernet driver of looper-rt has no such bus:

```text
looper.SimulationRefusedError: the firmware registered no Ethernet bus
```
