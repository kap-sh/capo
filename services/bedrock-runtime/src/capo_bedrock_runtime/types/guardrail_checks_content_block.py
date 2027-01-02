"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksContentBlock``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_checks_text_content


class GuardrailChecksContentBlockTextMember(TypedDict, closed=True):
    text: "capo_bedrock_runtime.types.guardrail_checks_text_content.GuardrailChecksTextContent"


GuardrailChecksContentBlock: TypeAlias = (
    GuardrailChecksContentBlockTextMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailChecksContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GuardrailChecksContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("GuardrailChecksContentBlock: no variant present")


def _redact_sensitive(value: GuardrailChecksContentBlock) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
