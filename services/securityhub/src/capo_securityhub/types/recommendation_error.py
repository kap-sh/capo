"""Generated from Smithy shape ``com.amazonaws.securityhub#RecommendationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class RecommendationError(TypedDict, closed=True):
    code: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The error code for a failed retrieval of a recommended policy for a finding.</p>"""
    message: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The error message for a failed retrieval of a recommended policy for a finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationError:
    out: RecommendationError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
