"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetWorkerItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_worker_item

BatchGetWorkerItems: TypeAlias = list[
    "capo_deadline.types.batch_get_worker_item.BatchGetWorkerItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetWorkerItems:
    import capo_deadline.types.batch_get_worker_item

    out: BatchGetWorkerItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_worker_item._deserialize_json(item))
    return out
