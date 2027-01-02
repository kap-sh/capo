"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessSystemContentBlock``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.sensitive_text


class HarnessSystemContentBlockTextMember(TypedDict, closed=True):
    text: "capo_bedrock_agentcore.types.sensitive_text.SensitiveText"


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


def _redact_sensitive(value: HarnessSystemContentBlock) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
