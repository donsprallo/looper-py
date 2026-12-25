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

## Example: read the logged values

`looper.decoding` takes the bytes apart. Its functions need no simulation, so
they read a recording of a real device as well.

```python
from looper.decoding import tecmp


def test_the_values_rise(simulation):
    simulation.advance(0.035)

    values = []
    for frame in simulation.ethernet.frames(ethertype=tecmp.ETHERTYPE):
        for entry in tecmp.decode(frame.payload):
            values.append(int.from_bytes(tecmp.can_data(entry).data, "big"))

    assert values == [5, 10, 15]
```

An entry has a `channel_id`, a `timestamp_ns` and its `data`. `can_data` reads
the CAN message in it; other kinds of data stay bytes. A length that does not
fit raises a `ValueError` that says which one.

`looper.decoding.xcp` does the same for the datagrams of XCP on Ethernet. It
takes what a UDP socket received, not the payload of an Ethernet frame.

```{note}
`xcp.decode` reads the length and the counter in front of each packet as little
endian. That is not confirmed against a recording of a real device. If the
lengths do not fit yours, try `xcp.decode(datagram, byte_order="big")`.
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
    assert asked.destination_text == "broadcast"
    assert answered.destination == TESTER_MAC
```

A frame arrives as it is written. A real network card fills a short one up to 60
bytes, and `ljust(46, ...)` does it here.

## Example: connect a tool of your own

A logger or a test tool that is a program of its own does not read the recording. Open the
bus on a UDP port for it. One datagram is one frame, from its destination address on:

```python
import socket


def test_the_tool_gets_the_values(simulation):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as tool:
        tool.bind(("127.0.0.1", 0))
        tool.settimeout(5.0)
        peer = f"127.0.0.1:{tool.getsockname()[1]}"
        breakout = simulation.open_breakout("ETH0", as_="udp", peer=peer)

        simulation.advance(0.012)
        frame = tool.recv(2048)
        assert frame[12:14] == b"\x99\xfe"

        tool.sendto(frame, ("127.0.0.1", breakout.number))      # to the firmware
```

- `port=` chooses the port. Without it any free one is taken, so that two simulations at
  once do not meet; `breakout.number` names it.
- `peer=` is where the firmware's frames go. Without it they go to whoever wrote last, and
  to nobody before that.
- Only programs on this computer are reached. An address beyond it is refused here; it
  belongs into `[[breakouts]]` of `looper.toml`.

UDP can lose a frame, and nobody counts it. A test that needs every frame reads
`simulation.ethernet.frames`.

## When it fails

```text
FAIL  ETH0 0x99FE: expected at least 10 frames, saw 0, and 10 refused (The link was down.)
```

The firmware sent ten frames and nobody took them. The reason stands behind the count.
Each frame has it too, in `frame.loss` and `frame.refused_text`:

```python
lost = [frame for frame in simulation.ethernet.frames() if not frame.accepted]
assert {frame.loss for frame in lost} == {looper.EthernetLoss.LINK_DOWN}
assert not simulation.ethernet.bus.link_up      # how it stands now
```

A firmware without an Ethernet driver of looper-rt has no such bus:

```text
looper.SimulationRefusedError: the firmware registered no Ethernet bus
```
