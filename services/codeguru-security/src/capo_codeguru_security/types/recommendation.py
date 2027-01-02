"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#Recommendation``."""

from typing_extensions import NotRequired, TypedDict


class Recommendation(TypedDict, closed=True):
    text: NotRequired["str"]
    """<p>The recommended course of action to remediate the finding.</p>"""
    url: NotRequired["str"]
    """<p>The URL address to the recommendation for remediating the finding. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Recommendation:
    out: Recommendation = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
