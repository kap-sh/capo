"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListPurchaseOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.next_token
    import capo_marketplace_discovery.types.purchase_option_summary_list


class ListPurchaseOptionsOutput(TypedDict, closed=True):
    purchase_options: NotRequired[
        "capo_marketplace_discovery.types.purchase_option_summary_list.PurchaseOptionSummaryList"
    ]
    """<p>The purchase options available to you. Each option is an offer for a single product, an offer set spanning multiple products, or a principal offer whose terms apply across multiple products.</p>"""
    next_token: NotRequired["capo_marketplace_discovery.types.next_token.NextToken"]
    """<p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPurchaseOptionsOutput) -> dict:
    out: dict = {}
    if "purchase_options" in value:
        import capo_marketplace_discovery.types.purchase_option_summary_list

        out["purchaseOptions"] = (
            capo_marketplace_discovery.types.purchase_option_summary_list.serialize_json(
                value["purchase_options"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListPurchaseOptionsOutput:
    out: ListPurchaseOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("purchaseOptions") is not None:
        import capo_marketplace_discovery.types.purchase_option_summary_list

        out["purchase_options"] = (
            capo_marketplace_discovery.types.purchase_option_summary_list.deserialize_json(
                data["purchaseOptions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
