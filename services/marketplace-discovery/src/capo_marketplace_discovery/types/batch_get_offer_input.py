"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetOfferInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_offer_request_entry_list


class BatchGetOfferInput(TypedDict, closed=True):
    requests: "capo_marketplace_discovery.types.batch_get_offer_request_entry_list.BatchGetOfferRequestEntryList"
    """<p>The offers to retrieve. Each entry contains an offer ID and its own locale. Offer IDs must be unique within a request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetOfferInput) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.batch_get_offer_request_entry_list

    out["requests"] = (
        capo_marketplace_discovery.types.batch_get_offer_request_entry_list.serialize_json(
            value["requests"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchGetOfferInput:
    out: BatchGetOfferInput = {}  # type: ignore[typeddict-item]
    if data.get("requests") is not None:
        import capo_marketplace_discovery.types.batch_get_offer_request_entry_list

        out["requests"] = (
            capo_marketplace_discovery.types.batch_get_offer_request_entry_list.deserialize_json(
                data["requests"]
            )
        )
    else:
        out["requests"] = []
    return out
