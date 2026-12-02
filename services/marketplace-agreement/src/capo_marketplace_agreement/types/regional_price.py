"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#RegionalPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.aws_region
    import capo_marketplace_agreement.types.bounded_string


class RegionalPrice(TypedDict, closed=True):
    region: "capo_marketplace_agreement.types.aws_region.AWSRegion"
    """<p>The AWS Region that the price override applies to.</p>"""
    price: "capo_marketplace_agreement.types.bounded_string.BoundedString"
    """<p>The per unit price for the product dimension in the specified AWS Region.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: RegionalPrice) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    out["price"] = value["price"]
    return out


def deserialize_aws_json_1_0(data: dict) -> RegionalPrice:
    out: RegionalPrice = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("price") is not None:
        out["price"] = data["price"]
    else:
        out["price"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RegionalPrice) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    out["price"] = value["price"]
    return out


def deserialize_cbor(data: dict) -> RegionalPrice:
    out: RegionalPrice = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("price") is not None:
        out["price"] = data["price"]
    else:
        out["price"] = ""
    return out
