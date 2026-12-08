"""A board's peripheral registers, as the server reads them from the chip's SVD file (BD4).

The map -- peripherals, their registers and fields -- and the values read
from the chip are the server's: it parses the SVD, reads through the probe,
and names every field's value. Registers are only read, never written, and
one whose reading changes the chip (SVD ``readAction``: a status register
that clears a flag) is read only when a test asks for it by name.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RegisterField:
    """A field of a register, as the SVD describes it.

    Attributes:
        name: ``IDR5``.
        bit_offset: Its lowest bit.
        bit_width: How many bits it has.
        description: The SVD's words for it.
        access_text: ``read-only``, ``read-write`` or ``write-only``.
    """

    name: str
    bit_offset: int
    bit_width: int
    description: str = ""
    access_text: str = ""


@dataclass(frozen=True)
class PeripheralRegister:
    """A register of a peripheral, as the SVD describes it.

    Attributes:
        register_id: Its number in this map; what a read names.
        name: ``IDR``.
        address: Its address on the chip.
        size_bits: How wide it is.
        description: The SVD's words for it.
        access_text: ``read-only``, ``read-write`` or ``write-only``.
        read_has_side_effect: Reading it changes the chip, so it is read only
            when asked for with ``with_side_effects=True``.
        side_effect_text: ``Reading clears RXNE; it is read only when you ask.``
        fields: Its fields, lowest bit first.
        reset_value: What it holds after a reset.
    """

    register_id: int
    name: str
    address: int
    size_bits: int = 32
    description: str = ""
    access_text: str = ""
    read_has_side_effect: bool = False
    side_effect_text: str = ""
    fields: tuple[RegisterField, ...] = ()
    reset_value: int = 0


@dataclass(frozen=True)
class Peripheral:
    """A peripheral of the chip and its registers.

    Attributes:
        name: ``GPIOA``.
        group_name: ``GPIO``.
        base_address: Where its registers begin.
        description: The SVD's words for it.
        registers: Its registers, in the SVD's order.
    """

    name: str
    group_name: str = ""
    base_address: int = 0
    description: str = ""
    registers: tuple[PeripheralRegister, ...] = ()


@dataclass(frozen=True)
class RegisterMap:
    """Every peripheral of the chip, or why there is no map.

    Attributes:
        source_text: ``STM32L151.svd · 58 peripherals · 1 204 registers``.
        peripherals: The chip's peripherals, in the SVD's order.
        unavailable_text: Why there is none, with what to do: ``Name the
            chip's SVD file in [target] svd; …``; empty when there is one.
    """

    source_text: str = ""
    peripherals: tuple[Peripheral, ...] = ()
    unavailable_text: str = ""

    def register(self, path: str) -> PeripheralRegister:
        """The register ``PERIPHERAL.REGISTER``, such as ``GPIOA.IDR``.

        Raises:
            KeyError: If the map has no such register.
        """
        peripheral_name, _, register_name = path.partition(".")
        found = next(
            (
                register
                for peripheral in self.peripherals
                if peripheral.name == peripheral_name
                for register in peripheral.registers
                if register.name == register_name
            ),
            None,
        )
        if found is None:
            raise KeyError(f"the register map has no {path}")
        return found


@dataclass(frozen=True)
class FieldValue:
    """A field's value as read.

    Attributes:
        name: ``MODER5``.
        value: The field's bits as a number.
        value_text: The server's words for it, ``1 · output`` or ``0x3``.
    """

    name: str
    value: int
    value_text: str = ""


@dataclass(frozen=True)
class RegisterValue:
    """A register as read from the chip.

    Attributes:
        register_id: Which register of the map.
        raw: Its bits; 0 when it was not read.
        display_value: ``0x0000_200C``; empty when it was not read.
        fields: Every field's value, named.
        read: Whether it was read: not a register whose reading changes the
            chip unless asked, and never a write-only one.
        problem_text: What stands in the way of a sensible value, ``the
            peripheral's clock is off: RCC.AHBENR.GPIOAEN is 0``.
        note: About the whole reading, ``read while the core runs: values may
            be a moment apart``.
    """

    register_id: int
    raw: int = 0
    display_value: str = ""
    fields: tuple[FieldValue, ...] = ()
    read: bool = False
    problem_text: str = ""
    note: str = ""

    def field(self, name: str) -> FieldValue:
        """The field of that name, ``value.field("IDR5").value``.

        Raises:
            KeyError: If the register has no field of that name.
        """
        found = next((one for one in self.fields if one.name == name), None)
        if found is None:
            raise KeyError(f"no field {name}; the fields are {[one.name for one in self.fields]}")
        return found
