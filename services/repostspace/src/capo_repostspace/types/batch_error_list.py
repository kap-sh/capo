"""Generated from Smithy shape ``com.amazonaws.repostspace#BatchErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_repostspace.types.batch_error

BatchErrorList: TypeAlias = list["capo_repostspace.types.batch_error.BatchError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchErrorList:
    import capo_repostspace.types.batch_error

    out: BatchErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_repostspace.types.batch_error._deserialize_json(item))
    return out
