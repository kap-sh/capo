"""Generated from Smithy shape ``com.amazonaws.imagebuilder#RemediationRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string


class RemediationRecommendation(TypedDict, closed=True):
    text: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The recommended course of action to remediate the finding.</p>"""
    url: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>A link to more information about the recommended remediation for this vulnerability.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemediationRecommendation:
    out: RemediationRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
