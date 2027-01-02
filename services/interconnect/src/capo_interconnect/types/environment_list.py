"""Generated from Smithy shape ``com.amazonaws.interconnect#EnvironmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_interconnect.types.environment

EnvironmentList: TypeAlias = list["capo_interconnect.types.environment.Environment"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EnvironmentList:
    import capo_interconnect.types.environment

    out: EnvironmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_interconnect.types.environment._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EnvironmentList:
    import capo_interconnect.types.environment

    out: EnvironmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_interconnect.types.environment._deserialize_cbor(item))
    return out
