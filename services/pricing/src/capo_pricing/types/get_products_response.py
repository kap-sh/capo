"""Generated from Smithy shape ``com.amazonaws.pricing#GetProductsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pricing.types.format_version
    import capo_pricing.types.price_list_json_items
    import capo_pricing.types.string


class GetProductsResponse(TypedDict, closed=True):
    format_version: NotRequired["capo_pricing.types.format_version.FormatVersion"]
    """<p>The format version of the response. For example, aws_v1.</p>"""
    price_list: NotRequired[
        "capo_pricing.types.price_list_json_items.PriceListJsonItems"
    ]
    """<p>The list of products that match your filters. The list contains both the product metadata and the price information.</p>"""
    next_token: NotRequired["capo_pricing.types.string.String"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetProductsResponse:
    out: GetProductsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FormatVersion") is not None:
        out["format_version"] = data["FormatVersion"]
    if data.get("PriceList") is not None:
        import capo_pricing.types.price_list_json_items

        out["price_list"] = (
            capo_pricing.types.price_list_json_items._deserialize_aws_json_1_1(
                data["PriceList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
