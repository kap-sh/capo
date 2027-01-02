"""Generated from Smithy shape ``com.amazonaws.appsync#Functions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.function_configuration

Functions: TypeAlias = list[
    "capo_appsync.types.function_configuration.FunctionConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Functions:
    import capo_appsync.types.function_configuration

    out: Functions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.function_configuration._deserialize_json(item))
    return out
