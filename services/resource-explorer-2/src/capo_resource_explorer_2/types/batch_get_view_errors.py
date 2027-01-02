"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#BatchGetViewErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.batch_get_view_error

BatchGetViewErrors: TypeAlias = list[
    "capo_resource_explorer_2.types.batch_get_view_error.BatchGetViewError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetViewErrors:
    import capo_resource_explorer_2.types.batch_get_view_error

    out: BatchGetViewErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_explorer_2.types.batch_get_view_error._deserialize_json(item)
        )
    return out
