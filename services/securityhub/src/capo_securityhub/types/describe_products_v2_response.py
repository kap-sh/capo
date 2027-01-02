"""Generated from Smithy shape ``com.amazonaws.securityhub#DescribeProductsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.products_v2_list


class DescribeProductsV2Response(TypedDict, closed=True):
    products_v2: NotRequired["capo_securityhub.types.products_v2_list.ProductsV2List"]
    """<p>Gets information about the product integration.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeProductsV2Response:
    out: DescribeProductsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("ProductsV2") is not None:
        import capo_securityhub.types.products_v2_list

        out["products_v2"] = capo_securityhub.types.products_v2_list._deserialize_json(
            data["ProductsV2"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
