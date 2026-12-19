"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetOfferRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_offer_request_entry

BatchGetOfferRequestEntryList: TypeAlias = list[
    "capo_marketplace_discovery.types.batch_get_offer_request_entry.BatchGetOfferRequestEntry"
]


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetOfferRequestEntryList) -> list:
    import capo_marketplace_discovery.types.batch_get_offer_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.batch_get_offer_request_entry.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> BatchGetOfferRequestEntryList:
    import capo_marketplace_discovery.types.batch_get_offer_request_entry

    out: BatchGetOfferRequestEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.batch_get_offer_request_entry.deserialize_json(
                item
            )
        )
    return out
