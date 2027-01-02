"""Generated from Smithy shape ``com.amazonaws.pricing#ListPriceListsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pricing.types.price_lists
    import capo_pricing.types.string


class ListPriceListsResponse(TypedDict, closed=True):
    price_lists: NotRequired["capo_pricing.types.price_lists.PriceLists"]
    """<p>The type of price list references that match your request. </p>"""
    next_token: NotRequired["capo_pricing.types.string.String"]
    """<p>The pagination token that indicates the next set of results to retrieve. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPriceListsResponse:
    out: ListPriceListsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PriceLists") is not None:
        import capo_pricing.types.price_lists

        out["price_lists"] = capo_pricing.types.price_lists._deserialize_aws_json_1_1(
            data["PriceLists"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
