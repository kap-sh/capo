"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CaptureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.capture

CaptureList: TypeAlias = list["capo_bedrock_agentcore.types.capture.Capture"]


# --- restJson1 ser/de ---
def serialize_json(value: CaptureList) -> list:
    import capo_bedrock_agentcore.types.capture

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.capture.serialize_json(item))
    return out


def deserialize_json(data: list) -> CaptureList:
    import capo_bedrock_agentcore.types.capture

    out: CaptureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.capture.deserialize_json(item))
    return out
