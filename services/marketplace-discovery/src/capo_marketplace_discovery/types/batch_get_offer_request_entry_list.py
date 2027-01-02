"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetOfferRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_offer_request_entry

BatchGetOfferRequestEntryList: TypeAlias = list[
    "capo_marketplace_discovery.types.batch_get_offer_request_entry.BatchGetOfferRequestEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetOfferRequestEntryList) -> list:
    import capo_marketplace_discovery.types.batch_get_offer_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.batch_get_offer_request_entry._serialize_json(
                item
            )
        )
    return out
