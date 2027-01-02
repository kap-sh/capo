"""Generated from Smithy shape ``com.amazonaws.directconnect#LagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.lag

LagList: TypeAlias = list["capo_direct_connect.types.lag.Lag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LagList:
    import capo_direct_connect.types.lag

    out: LagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.lag._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LagList:
    import capo_direct_connect.types.lag

    out: LagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.lag._deserialize_cbor(item))
    return out
