"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ToolNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.tool_name

ToolNameList: TypeAlias = list["capo_cloudwatchomni.types.tool_name.ToolName"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ToolNameList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> ToolNameList:
    return [item for item in data if item is not None]
