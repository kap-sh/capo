"""Generated from Smithy shape ``com.amazonaws.wafv2#DescribeAllManagedProductsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.managed_product_descriptors


class DescribeAllManagedProductsResponse(TypedDict, closed=True):
    managed_products: NotRequired[
        "capo_wafv2.types.managed_product_descriptors.ManagedProductDescriptors"
    ]
    """<p>High-level information for the Amazon Web Services Managed Rules rule groups and Amazon Web Services Marketplace managed rule groups. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAllManagedProductsResponse:
    out: DescribeAllManagedProductsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedProducts") is not None:
        import capo_wafv2.types.managed_product_descriptors

        out["managed_products"] = (
            capo_wafv2.types.managed_product_descriptors._deserialize_aws_json_1_1(
                data["ManagedProducts"]
            )
        )
    return out
