"""Generated from Smithy shape ``com.amazonaws.gamelift#ComputeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.compute

ComputeList: TypeAlias = list["capo_gamelift.types.compute.Compute"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComputeList:
    import capo_gamelift.types.compute

    out: ComputeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.compute._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ComputeList:
    import capo_gamelift.types.compute

    out: ComputeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.compute._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ComputeList) -> list[Any]:
    import capo_gamelift.types.compute

    return [capo_gamelift.types.compute._redact_sensitive(item) for item in value]
