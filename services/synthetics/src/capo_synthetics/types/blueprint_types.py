"""Generated from Smithy shape ``com.amazonaws.synthetics#BlueprintTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.blueprint_type

BlueprintTypes: TypeAlias = list["capo_synthetics.types.blueprint_type.BlueprintType"]


# --- restJson1 ser/de ---
def _serialize_json(value: BlueprintTypes) -> list:
    return list(value)


def _deserialize_json(data: list) -> BlueprintTypes:
    return [item for item in data if item is not None]
