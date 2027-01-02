"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailCoverage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_image_coverage
    import capo_bedrock_runtime.types.guardrail_text_characters_coverage


class GuardrailCoverage(TypedDict, closed=True):
    text_characters: NotRequired[
        "capo_bedrock_runtime.types.guardrail_text_characters_coverage.GuardrailTextCharactersCoverage"
    ]
    """<p>The text characters of the guardrail coverage details.</p>"""
    images: NotRequired[
        "capo_bedrock_runtime.types.guardrail_image_coverage.GuardrailImageCoverage"
    ]
    """<p>The guardrail coverage for images (the number of images that guardrails guarded).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailCoverage:
    out: GuardrailCoverage = {}  # type: ignore[typeddict-item]
    if data.get("textCharacters") is not None:
        import capo_bedrock_runtime.types.guardrail_text_characters_coverage

        out["text_characters"] = (
            capo_bedrock_runtime.types.guardrail_text_characters_coverage._deserialize_json(
                data["textCharacters"]
            )
        )
    if data.get("images") is not None:
        import capo_bedrock_runtime.types.guardrail_image_coverage

        out["images"] = (
            capo_bedrock_runtime.types.guardrail_image_coverage._deserialize_json(
                data["images"]
            )
        )
    return out
