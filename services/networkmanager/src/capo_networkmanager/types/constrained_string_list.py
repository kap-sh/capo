"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConstrainedStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string

ConstrainedStringList: TypeAlias = list[
    "capo_networkmanager.types.constrained_string.ConstrainedString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConstrainedStringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ConstrainedStringList:
    return [item for item in data if item is not None]
