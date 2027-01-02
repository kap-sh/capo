"""Generated from Smithy shape ``com.amazonaws.snowball#DescribeAddressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.address_id


class DescribeAddressRequest(TypedDict, closed=True):
    address_id: "capo_snowball.types.address_id.AddressId"
    """<p>The automatically generated ID for a specific address.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeAddressRequest) -> dict:
    out: dict = {}
    out["AddressId"] = value["address_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeAddressRequest) -> dict:
    out: dict = {}
    out["AddressId"] = value["address_id"]
    return out
