"""Generated from Smithy shape ``com.amazonaws.kendra#AdditionalResultAttributeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.text_with_highlights


class AdditionalResultAttributeValue(TypedDict, closed=True):
    text_with_highlights_value: NotRequired[
        "capo_kendra.types.text_with_highlights.TextWithHighlights"
    ]
    """<p>The text associated with the attribute and information about the highlight to apply to the text.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdditionalResultAttributeValue:
    out: AdditionalResultAttributeValue = {}  # type: ignore[typeddict-item]
    if data.get("TextWithHighlightsValue") is not None:
        import capo_kendra.types.text_with_highlights

        out["text_with_highlights_value"] = (
            capo_kendra.types.text_with_highlights._deserialize_aws_json_1_1(
                data["TextWithHighlightsValue"]
            )
        )
    return out
