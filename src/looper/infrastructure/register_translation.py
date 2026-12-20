"""Register maps and values, a board's or a simulation's chips', as the domain's (BD4, F)."""

from __future__ import annotations

from looper.domain.model.registers import (
    FieldValue,
    Peripheral,
    PeripheralRegister,
    RegisterField,
    RegisterMap,
    RegisterValue,
)
from looper.infrastructure.contract import looper_inspector_pb2 as contract


def register_map_of(message: contract.RegisterMap) -> RegisterMap:
    """Every peripheral with its registers and fields, or why there is no map."""
    return RegisterMap(
        source_text=message.source_text,
        peripherals=tuple(_peripheral_of(one) for one in message.peripherals),
        unavailable_text=message.unavailable_text,
        not_simulated_text=message.not_simulated_text,
    )


def _peripheral_of(message: contract.PeripheralView) -> Peripheral:
    return Peripheral(
        name=message.name,
        group_name=message.group_name,
        base_address=message.base_address,
        description=message.description,
        registers=tuple(_register_of(one) for one in message.registers),
        place_text=message.place_text,
        unavailable_text=message.unavailable_text,
    )


def _register_of(message: contract.RegisterView) -> PeripheralRegister:
    return PeripheralRegister(
        register_id=message.register_id,
        name=message.name,
        address=message.address,
        size_bits=message.size_bits,
        description=message.description,
        access_text=message.access_text,
        read_has_side_effect=message.read_has_side_effect,
        side_effect_text=message.side_effect_text,
        fields=tuple(
            RegisterField(one.name, one.bit_offset, one.bit_width, one.description, one.access_text)
            for one in message.fields
        ),
        reset_value=message.reset_value,
    )


def register_values_of(message: contract.RegisterValues) -> tuple[RegisterValue, ...]:
    """The registers as read, each carrying the note about the whole reading."""
    return tuple(
        RegisterValue(
            register_id=one.register_id,
            raw=one.raw,
            display_value=one.display_value,
            fields=tuple(
                FieldValue(each.name, each.value, each.value_text, each.chain_text)
                for each in one.fields
            ),
            read=one.read,
            problem_text=one.problem_text,
            note=message.note,
            poked=one.poked,
            poke_text=one.poke_text,
        )
        for one in message.values
    )
