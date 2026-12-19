"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetProductRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_product_request_entry

BatchGetProductRequestEntryList: TypeAlias = list[
    "capo_marketplace_discovery.types.batch_get_product_request_entry.BatchGetProductRequestEntry"
]


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetProductRequestEntryList) -> list:
    import capo_marketplace_discovery.types.batch_get_product_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.batch_get_product_request_entry.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> BatchGetProductRequestEntryList:
    import capo_marketplace_discovery.types.batch_get_product_request_entry

    out: BatchGetProductRequestEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.batch_get_product_request_entry.deserialize_json(
                item
            )
        )
    return out
