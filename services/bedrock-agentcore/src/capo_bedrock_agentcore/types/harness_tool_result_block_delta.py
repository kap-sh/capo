"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessToolResultBlockDelta``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.sensitive_json
    import capo_bedrock_agentcore.types.sensitive_text


class HarnessToolResultBlockDeltaTextMember(TypedDict, closed=True):
    text: "capo_bedrock_agentcore.types.sensitive_text.SensitiveText"


class HarnessToolResultBlockDeltaJsonMember(TypedDict, closed=True):
    json: "capo_bedrock_agentcore.types.sensitive_json.SensitiveJson"


HarnessToolResultBlockDelta: TypeAlias = (
    HarnessToolResultBlockDeltaTextMember
    | HarnessToolResultBlockDeltaJsonMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessToolResultBlockDelta:
    if data.get("text") is not None:
        return {"text": data["text"]}
    elif data.get("json") is not None:
        return {"json": data["json"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "HarnessToolResultBlockDelta: no recognized variant key"
        )


def _redact_sensitive(value: HarnessToolResultBlockDelta) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    if "json" in value:
        out["json"] = "*** Sensitive Data Redacted ***"
    return out
