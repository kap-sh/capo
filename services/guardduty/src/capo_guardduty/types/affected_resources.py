"""Generated from Smithy shape ``com.amazonaws.guardduty#AffectedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

AffectedResources: TypeAlias = dict[
    "capo_guardduty.types.string.String", "capo_guardduty.types.string.String"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AffectedResources:
    out: AffectedResources = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
