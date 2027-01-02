"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ScalarFunctionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.scalar_functions

ScalarFunctionsList: TypeAlias = list[
    "capo_cleanrooms.types.scalar_functions.ScalarFunctions"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScalarFunctionsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ScalarFunctionsList:
    return [item for item in data if item is not None]
