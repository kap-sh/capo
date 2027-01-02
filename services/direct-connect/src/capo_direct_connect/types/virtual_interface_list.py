"""Generated from Smithy shape ``com.amazonaws.directconnect#VirtualInterfaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.virtual_interface

VirtualInterfaceList: TypeAlias = list[
    "capo_direct_connect.types.virtual_interface.VirtualInterface"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VirtualInterfaceList:
    import capo_direct_connect.types.virtual_interface

    out: VirtualInterfaceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.virtual_interface._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> VirtualInterfaceList:
    import capo_direct_connect.types.virtual_interface

    out: VirtualInterfaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.virtual_interface._deserialize_cbor(item))
    return out
