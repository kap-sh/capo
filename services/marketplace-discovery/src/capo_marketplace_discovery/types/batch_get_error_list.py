"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_error

BatchGetErrorList: TypeAlias = list[
    "capo_marketplace_discovery.types.batch_get_error.BatchGetError"
]


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetErrorList) -> list:
    import capo_marketplace_discovery.types.batch_get_error

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.batch_get_error.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> BatchGetErrorList:
    import capo_marketplace_discovery.types.batch_get_error

    out: BatchGetErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.batch_get_error.deserialize_json(item)
        )
    return out
