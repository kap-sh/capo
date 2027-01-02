"""Generated from Smithy shape ``com.amazonaws.wafv2#DescribeManagedProductsByVendorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.managed_product_descriptors


class DescribeManagedProductsByVendorResponse(TypedDict, closed=True):
    managed_products: NotRequired[
        "capo_wafv2.types.managed_product_descriptors.ManagedProductDescriptors"
    ]
    """<p>High-level information for the managed rule groups owned by the specified vendor. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeManagedProductsByVendorResponse:
    out: DescribeManagedProductsByVendorResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedProducts") is not None:
        import capo_wafv2.types.managed_product_descriptors

        out["managed_products"] = (
            capo_wafv2.types.managed_product_descriptors._deserialize_aws_json_1_1(
                data["ManagedProducts"]
            )
        )
    return out
