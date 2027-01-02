"""Generated from Smithy shape ``com.amazonaws.mailmanager#AddressLists``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.address_list

AddressLists: TypeAlias = list["capo_mailmanager.types.address_list.AddressList"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AddressLists:
    import capo_mailmanager.types.address_list

    out: AddressLists = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.address_list._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AddressLists:
    import capo_mailmanager.types.address_list

    out: AddressLists = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.address_list._deserialize_cbor(item))
    return out
