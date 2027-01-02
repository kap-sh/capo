"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceLogGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.log_group_name

TraceLogGroupList: TypeAlias = list[
    "capo_cloudwatchomni.types.log_group_name.LogGroupName"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TraceLogGroupList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> TraceLogGroupList:
    return [item for item in data if item is not None]
