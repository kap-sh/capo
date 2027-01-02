"""Generated from Smithy shape ``com.amazonaws.xray#ValuesWithServiceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.value_with_service_ids

ValuesWithServiceIds: TypeAlias = list[
    "capo_xray.types.value_with_service_ids.ValueWithServiceIds"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValuesWithServiceIds:
    import capo_xray.types.value_with_service_ids

    out: ValuesWithServiceIds = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.value_with_service_ids._deserialize_json(item))
    return out
