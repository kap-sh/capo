"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContentBlock``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_image_block
    import capo_bedrock_runtime.types.guardrail_text_block


class GuardrailContentBlockTextMember(TypedDict, closed=True):
    text: "capo_bedrock_runtime.types.guardrail_text_block.GuardrailTextBlock"


class GuardrailContentBlockImageMember(TypedDict, closed=True):
    image: "capo_bedrock_runtime.types.guardrail_image_block.GuardrailImageBlock"


GuardrailContentBlock: TypeAlias = (
    GuardrailContentBlockTextMember
    | GuardrailContentBlockImageMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GuardrailContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        import capo_bedrock_runtime.types.guardrail_text_block

        return {
            "text": capo_bedrock_runtime.types.guardrail_text_block._serialize_json(
                value["text"]
            )
        }
    elif "image" in value:
        import capo_bedrock_runtime.types.guardrail_image_block

        return {
            "image": capo_bedrock_runtime.types.guardrail_image_block._serialize_json(
                value["image"]
            )
        }
    else:
        raise SerializationError("GuardrailContentBlock: no variant present")


def _redact_sensitive(value: GuardrailContentBlock) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "image" in value:
        out["image"] = "*** Sensitive Data Redacted ***"
    return out
