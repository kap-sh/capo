"""Generated from Smithy shape ``com.amazonaws.securityhub#Recommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class Recommendation(TypedDict, closed=True):
    text: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Describes the recommended steps to take to remediate an issue identified in a finding.</p> <p>Length Constraints: Minimum of 1 length. Maximum of 512 length.</p>"""
    url: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A URL to a page or site that contains information about how to remediate a finding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Recommendation) -> dict:
    out: dict = {}
    if "text" in value:
        out["Text"] = value["text"]
    if "url" in value:
        out["Url"] = value["url"]
    return out


def _deserialize_json(data: dict) -> Recommendation:
    out: Recommendation = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
