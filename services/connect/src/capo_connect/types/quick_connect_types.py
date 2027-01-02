"""Generated from Smithy shape ``com.amazonaws.connect#QuickConnectTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.quick_connect_type

QuickConnectTypes: TypeAlias = list[
    "capo_connect.types.quick_connect_type.QuickConnectType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuickConnectTypes) -> list:
    import capo_connect.types.quick_connect_type

    out: list = []
    for item in value:
        out.append(capo_connect.types.quick_connect_type._serialize_json(item))
    return out
