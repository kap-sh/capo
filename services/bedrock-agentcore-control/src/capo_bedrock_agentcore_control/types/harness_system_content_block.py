"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessSystemContentBlock``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.sensitive_text


class HarnessSystemContentBlockTextMember(TypedDict, closed=True):
    text: "capo_bedrock_agentcore_control.types.sensitive_text.SensitiveText"


HarnessSystemContentBlock: TypeAlias = (
    HarnessSystemContentBlockTextMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessSystemContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessSystemContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("HarnessSystemContentBlock: no variant present")


def _deserialize_json(data: dict) -> HarnessSystemContentBlock:
    if data.get("text") is not None:
        return {"text": data["text"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "HarnessSystemContentBlock: no recognized variant key"
        )


def _redact_sensitive(value: HarnessSystemContentBlock) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
