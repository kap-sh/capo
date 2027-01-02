"""Generated from Smithy shape ``com.amazonaws.guardduty#CountBySeverity``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string

CountBySeverity: TypeAlias = dict[
    "capo_guardduty.types.string.String", "capo_guardduty.types.integer.Integer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CountBySeverity:
    out: CountBySeverity = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
