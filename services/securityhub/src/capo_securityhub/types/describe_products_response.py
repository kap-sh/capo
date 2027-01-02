"""Generated from Smithy shape ``com.amazonaws.securityhub#DescribeProductsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.products_list


class DescribeProductsResponse(TypedDict, closed=True):
    products: NotRequired["capo_securityhub.types.products_list.ProductsList"]
    """<p>A list of products, including details for each product.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeProductsResponse:
    out: DescribeProductsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Products") is not None:
        import capo_securityhub.types.products_list

        out["products"] = capo_securityhub.types.products_list._deserialize_json(
            data["Products"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
