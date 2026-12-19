"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DimensionDiscount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.bounded_string
    import capo_marketplace_agreement.types.discount_percentage


class DimensionDiscount(TypedDict, closed=True):
    dimension_key: NotRequired[
        "capo_marketplace_agreement.types.bounded_string.BoundedString"
    ]
    """<p>The key of the dimension that the discount applies to.</p>"""
    discount_percentage: NotRequired[
        "capo_marketplace_agreement.types.discount_percentage.DiscountPercentage"
    ]
    """<p>The discount percentage, from <code>0</code> to <code>100</code> with up to two decimal places (for example, <code>30.00</code>).</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DimensionDiscount) -> dict:
    out: dict = {}
    if "dimension_key" in value:
        out["dimensionKey"] = value["dimension_key"]
    if "discount_percentage" in value:
        out["discountPercentage"] = value["discount_percentage"]
    return out


def deserialize_aws_json_1_0(data: dict) -> DimensionDiscount:
    out: DimensionDiscount = {}  # type: ignore[typeddict-item]
    if data.get("dimensionKey") is not None:
        out["dimension_key"] = data["dimensionKey"]
    if data.get("discountPercentage") is not None:
        out["discount_percentage"] = data["discountPercentage"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DimensionDiscount) -> dict:
    out: dict = {}
    if "dimension_key" in value:
        out["dimensionKey"] = value["dimension_key"]
    if "discount_percentage" in value:
        out["discountPercentage"] = value["discount_percentage"]
    return out


def deserialize_cbor(data: dict) -> DimensionDiscount:
    out: DimensionDiscount = {}  # type: ignore[typeddict-item]
    if data.get("dimensionKey") is not None:
        out["dimension_key"] = data["dimensionKey"]
    if data.get("discountPercentage") is not None:
        out["discount_percentage"] = data["discountPercentage"]
    return out
