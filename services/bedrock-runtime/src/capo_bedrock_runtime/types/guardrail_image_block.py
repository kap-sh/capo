"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailImageBlock``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_image_format
    import capo_bedrock_runtime.types.guardrail_image_source


class GuardrailImageBlock(TypedDict, closed=True):
    format: "capo_bedrock_runtime.types.guardrail_image_format.GuardrailImageFormat"
    """<p>The format details for the file type of the image blocked by the guardrail.</p>"""
    source: "capo_bedrock_runtime.types.guardrail_image_source.GuardrailImageSource"
    """<p>The image source (image bytes) details of the image blocked by the guardrail.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailImageBlock) -> dict:
    out: dict = {}
    import capo_bedrock_runtime.types.guardrail_image_format

    out["format"] = capo_bedrock_runtime.types.guardrail_image_format._serialize_json(
        value["format"]
    )
    import capo_bedrock_runtime.types.guardrail_image_source

    out["source"] = capo_bedrock_runtime.types.guardrail_image_source._serialize_json(
        value["source"]
    )
    return out
