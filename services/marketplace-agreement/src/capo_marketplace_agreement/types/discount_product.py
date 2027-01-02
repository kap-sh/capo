"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DiscountProduct``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.discount_product_id


class DiscountProduct(TypedDict, closed=True):
    id: NotRequired[
        "capo_marketplace_agreement.types.discount_product_id.DiscountProductId"
    ]
    """<p>The unique identifier of the product.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DiscountProduct:
    out: DiscountProduct = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DiscountProduct:
    out: DiscountProduct = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
