"""Generated from Smithy shape ``com.amazonaws.guardduty#CountByResourceType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.long
    import capo_guardduty.types.resource_type

CountByResourceType: TypeAlias = dict[
    "capo_guardduty.types.resource_type.ResourceType", "capo_guardduty.types.long.Long"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CountByResourceType:
    out: CountByResourceType = {}
    for key, value in data.items():
        import capo_guardduty.types.resource_type

        if value is None:
            continue
        out[capo_guardduty.types.resource_type._deserialize_json(key)] = value
    return out
