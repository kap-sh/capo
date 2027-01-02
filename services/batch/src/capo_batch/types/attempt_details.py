"""Generated from Smithy shape ``com.amazonaws.batch#AttemptDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.attempt_detail

AttemptDetails: TypeAlias = list["capo_batch.types.attempt_detail.AttemptDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttemptDetails:
    import capo_batch.types.attempt_detail

    out: AttemptDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.attempt_detail._deserialize_json(item))
    return out
