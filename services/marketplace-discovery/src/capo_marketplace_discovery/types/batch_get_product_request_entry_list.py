"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetProductRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_product_request_entry

BatchGetProductRequestEntryList: TypeAlias = list[
    "capo_marketplace_discovery.types.batch_get_product_request_entry.BatchGetProductRequestEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetProductRequestEntryList) -> list:
    import capo_marketplace_discovery.types.batch_get_product_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.batch_get_product_request_entry._serialize_json(
                item
            )
        )
    return out
