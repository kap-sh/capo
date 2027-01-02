"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InputImage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.byte_content_blob
    import capo_bedrock_agent_runtime.types.input_image_format


class InputImage(TypedDict, closed=True):
    format: "capo_bedrock_agent_runtime.types.input_image_format.InputImageFormat"
    """<p>The format of the input image. Supported formats include png, gif, jpeg, and webp.</p>"""
    inline_content: "capo_bedrock_agent_runtime.types.byte_content_blob.ByteContentBlob"
    """<p>The base64-encoded image data for inline image content. Maximum size is 5MB.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InputImage) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.input_image_format

    out["format"] = capo_bedrock_agent_runtime.types.input_image_format._serialize_json(
        value["format"]
    )
    import capo_bedrock_agent_runtime.types.byte_content_blob

    out["inlineContent"] = (
        capo_bedrock_agent_runtime.types.byte_content_blob._serialize_json(
            value["inline_content"]
        )
    )
    return out


def _redact_sensitive(value: InputImage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "inline_content" in value:
        out["inline_content"] = "*** Sensitive Data Redacted ***"
    return out
