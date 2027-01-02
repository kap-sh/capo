"""Generated from Smithy shape ``com.amazonaws.ivs#BatchErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.batch_error

BatchErrors: TypeAlias = list["capo_ivs.types.batch_error.BatchError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchErrors:
    import capo_ivs.types.batch_error

    out: BatchErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.batch_error._deserialize_json(item))
    return out
