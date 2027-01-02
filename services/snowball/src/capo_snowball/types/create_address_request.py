"""Generated from Smithy shape ``com.amazonaws.snowball#CreateAddressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.address


class CreateAddressRequest(TypedDict, closed=True):
    address: "capo_snowball.types.address.Address"
    """<p>The address that you want the Snow device shipped to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateAddressRequest) -> dict:
    out: dict = {}
    import capo_snowball.types.address

    out["Address"] = capo_snowball.types.address._serialize_aws_json_1_1(
        value["address"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateAddressRequest) -> dict:
    out: dict = {}
    import capo_snowball.types.address

    out["Address"] = capo_snowball.types.address._serialize_cbor(value["address"])
    return out
