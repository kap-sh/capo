"""Generated from Smithy shape ``com.amazonaws.directconnect#InterconnectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.interconnect

InterconnectList: TypeAlias = list[
    "capo_direct_connect.types.interconnect.Interconnect"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InterconnectList:
    import capo_direct_connect.types.interconnect

    out: InterconnectList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.interconnect._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InterconnectList:
    import capo_direct_connect.types.interconnect

    out: InterconnectList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.interconnect._deserialize_cbor(item))
    return out
