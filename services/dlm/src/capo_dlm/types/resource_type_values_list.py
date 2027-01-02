"""Generated from Smithy shape ``com.amazonaws.dlm#ResourceTypeValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.resource_type_values

ResourceTypeValuesList: TypeAlias = list[
    "capo_dlm.types.resource_type_values.ResourceTypeValues"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTypeValuesList) -> list:
    import capo_dlm.types.resource_type_values

    out: list = []
    for item in value:
        out.append(capo_dlm.types.resource_type_values._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourceTypeValuesList:
    import capo_dlm.types.resource_type_values

    out: ResourceTypeValuesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.resource_type_values._deserialize_json(item))
    return out
