"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CaptureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.capture

CaptureList: TypeAlias = list["capo_bedrock_agentcore.types.capture.Capture"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CaptureList:
    import capo_bedrock_agentcore.types.capture

    out: CaptureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.capture._deserialize_json(item))
    return out
