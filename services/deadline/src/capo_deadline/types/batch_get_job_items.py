"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetJobItems``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_job_item

BatchGetJobItems: TypeAlias = list[
    "capo_deadline.types.batch_get_job_item.BatchGetJobItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetJobItems:
    import capo_deadline.types.batch_get_job_item

    out: BatchGetJobItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_job_item._deserialize_json(item))
    return out


def _redact_sensitive(value: BatchGetJobItems) -> list[Any]:
    import capo_deadline.types.batch_get_job_item

    return [
        capo_deadline.types.batch_get_job_item._redact_sensitive(item) for item in value
    ]
