"""Generated from Smithy shape ``com.amazonaws.continuum#ConditionStringSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.condition_scalar

ConditionStringSet: TypeAlias = list[
    "capo_continuum.types.condition_scalar.ConditionScalar"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionStringSet) -> list:
    return list(value)


def _deserialize_json(data: list) -> ConditionStringSet:
    return [item for item in data if item is not None]
