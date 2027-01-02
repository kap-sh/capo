"""Generated from Smithy shape ``com.amazonaws.codeconnections#HostList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeconnections.types.host

HostList: TypeAlias = list["capo_codeconnections.types.host.Host"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> HostList:
    import capo_codeconnections.types.host

    out: HostList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeconnections.types.host._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> HostList:
    import capo_codeconnections.types.host

    out: HostList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeconnections.types.host._deserialize_cbor(item))
    return out
