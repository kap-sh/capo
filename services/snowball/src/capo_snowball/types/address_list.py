"""Generated from Smithy shape ``com.amazonaws.snowball#AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snowball.types.address

AddressList: TypeAlias = list["capo_snowball.types.address.Address"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AddressList:
    import capo_snowball.types.address

    out: AddressList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.address._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AddressList:
    import capo_snowball.types.address

    out: AddressList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.address._deserialize_cbor(item))
    return out
