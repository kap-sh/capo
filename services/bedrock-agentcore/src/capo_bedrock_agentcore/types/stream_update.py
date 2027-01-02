"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#StreamUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.automation_stream_update


class StreamUpdateAutomationStreamUpdateMember(TypedDict, closed=True):
    automationStreamUpdate: (
        "capo_bedrock_agentcore.types.automation_stream_update.AutomationStreamUpdate"
    )


StreamUpdate: TypeAlias = StreamUpdateAutomationStreamUpdateMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: StreamUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"StreamUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "automationStreamUpdate" in value:
        import capo_bedrock_agentcore.types.automation_stream_update

        return {
            "automationStreamUpdate": capo_bedrock_agentcore.types.automation_stream_update._serialize_json(
                value["automationStreamUpdate"]
            )
        }
    else:
        raise SerializationError("StreamUpdate: no variant present")
