"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DiscountAppliesTo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.product_list


class DiscountAppliesTo(TypedDict, closed=True):
    products: NotRequired["capo_marketplace_agreement.types.product_list.ProductList"]
    """<p>The products that the discount rule applies to.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DiscountAppliesTo) -> dict:
    out: dict = {}
    if "products" in value:
        import capo_marketplace_agreement.types.product_list

        out["products"] = (
            capo_marketplace_agreement.types.product_list.serialize_aws_json_1_0(
                value["products"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> DiscountAppliesTo:
    out: DiscountAppliesTo = {}  # type: ignore[typeddict-item]
    if data.get("products") is not None:
        import capo_marketplace_agreement.types.product_list

        out["products"] = (
            capo_marketplace_agreement.types.product_list.deserialize_aws_json_1_0(
                data["products"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DiscountAppliesTo) -> dict:
    out: dict = {}
    if "products" in value:
        import capo_marketplace_agreement.types.product_list

        out["products"] = capo_marketplace_agreement.types.product_list.serialize_cbor(
            value["products"]
        )
    return out


def deserialize_cbor(data: dict) -> DiscountAppliesTo:
    out: DiscountAppliesTo = {}  # type: ignore[typeddict-item]
    if data.get("products") is not None:
        import capo_marketplace_agreement.types.product_list

        out["products"] = (
            capo_marketplace_agreement.types.product_list.deserialize_cbor(
                data["products"]
            )
        )
    return out
