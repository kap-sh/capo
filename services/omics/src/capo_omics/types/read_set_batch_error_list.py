"""Generated from Smithy shape ``com.amazonaws.omics#ReadSetBatchErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.read_set_batch_error

ReadSetBatchErrorList: TypeAlias = list[
    "capo_omics.types.read_set_batch_error.ReadSetBatchError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReadSetBatchErrorList:
    import capo_omics.types.read_set_batch_error

    out: ReadSetBatchErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.read_set_batch_error._deserialize_json(item))
    return out
