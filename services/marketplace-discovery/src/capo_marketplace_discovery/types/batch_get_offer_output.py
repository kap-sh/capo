"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetOfferOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_error_list
    import capo_marketplace_discovery.types.batch_get_offer_result_list


class BatchGetOfferOutput(TypedDict, closed=True):
    offers: "capo_marketplace_discovery.types.batch_get_offer_result_list.BatchGetOfferResultList"
    """<p>The offers that were found. Each item matches the <code>GetOffer</code> output for that offer and includes its own locale.</p>"""
    errors: "capo_marketplace_discovery.types.batch_get_error_list.BatchGetErrorList"
    """<p>Failures for individual offer IDs. The list is empty when every requested offer was returned. Each requested offer ID appears either in <code>offers</code> or in <code>errors</code>, never both.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetOfferOutput) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.batch_get_offer_result_list

    out["offers"] = (
        capo_marketplace_discovery.types.batch_get_offer_result_list.serialize_json(
            value["offers"]
        )
    )
    import capo_marketplace_discovery.types.batch_get_error_list

    out["errors"] = (
        capo_marketplace_discovery.types.batch_get_error_list.serialize_json(
            value["errors"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchGetOfferOutput:
    out: BatchGetOfferOutput = {}  # type: ignore[typeddict-item]
    if data.get("offers") is not None:
        import capo_marketplace_discovery.types.batch_get_offer_result_list

        out["offers"] = (
            capo_marketplace_discovery.types.batch_get_offer_result_list.deserialize_json(
                data["offers"]
            )
        )
    else:
        out["offers"] = []
    if data.get("errors") is not None:
        import capo_marketplace_discovery.types.batch_get_error_list

        out["errors"] = (
            capo_marketplace_discovery.types.batch_get_error_list.deserialize_json(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out
