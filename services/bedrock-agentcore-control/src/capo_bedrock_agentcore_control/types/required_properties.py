"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RequiredProperties``."""

from typing import TypeAlias

RequiredProperties: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: RequiredProperties) -> list:
    return list(value)


def _deserialize_json(data: list) -> RequiredProperties:
    return [item for item in data if item is not None]
