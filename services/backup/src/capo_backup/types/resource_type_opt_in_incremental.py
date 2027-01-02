"""Generated from Smithy shape ``com.amazonaws.backup#ResourceTypeOptInIncremental``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.is_enabled
    import capo_backup.types.resource_type

ResourceTypeOptInIncremental: TypeAlias = dict[
    "capo_backup.types.resource_type.ResourceType",
    "capo_backup.types.is_enabled.IsEnabled",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ResourceTypeOptInIncremental) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ResourceTypeOptInIncremental:
    out: ResourceTypeOptInIncremental = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
