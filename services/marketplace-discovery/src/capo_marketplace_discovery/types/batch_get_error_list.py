"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_error

BatchGetErrorList: TypeAlias = list[
    "capo_marketplace_discovery.types.batch_get_error.BatchGetError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetErrorList:
    import capo_marketplace_discovery.types.batch_get_error

    out: BatchGetErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.batch_get_error._deserialize_json(item)
        )
    return out
