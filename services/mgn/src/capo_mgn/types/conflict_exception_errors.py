"""Generated from Smithy shape ``com.amazonaws.mgn#ConflictExceptionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.error_details

ConflictExceptionErrors: TypeAlias = list["capo_mgn.types.error_details.ErrorDetails"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConflictExceptionErrors:
    import capo_mgn.types.error_details

    out: ConflictExceptionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.error_details._deserialize_json(item))
    return out
