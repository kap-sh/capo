"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EventList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.event

EventList: TypeAlias = list["capo_bedrock_agentcore.types.event.Event"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventList:
    import capo_bedrock_agentcore.types.event

    out: EventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.event._deserialize_json(item))
    return out


def _redact_sensitive(value: EventList) -> list[Any]:
    import capo_bedrock_agentcore.types.event

    return [
        capo_bedrock_agentcore.types.event._redact_sensitive(item) for item in value
    ]
