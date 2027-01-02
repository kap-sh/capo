"""Generated from Smithy shape ``com.amazonaws.inspector2#Recommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.non_empty_string


class Recommendation(TypedDict, closed=True):
    text: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The recommended course of action to remediate the finding.</p>"""
    url: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The URL address to the CVE remediation recommendations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Recommendation:
    out: Recommendation = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
