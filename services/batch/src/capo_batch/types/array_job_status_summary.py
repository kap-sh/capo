"""Generated from Smithy shape ``com.amazonaws.batch#ArrayJobStatusSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.string

ArrayJobStatusSummary: TypeAlias = dict[
    "capo_batch.types.string.String", "capo_batch.types.integer.Integer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ArrayJobStatusSummary:
    out: ArrayJobStatusSummary = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
