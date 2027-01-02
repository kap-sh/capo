"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceScoreEventDetails``."""

from typing_extensions import NotRequired, TypedDict


class ServiceScoreEventDetails(TypedDict, closed=True):
    title: "str"
    """<p>The title of the event.</p>"""
    description: NotRequired["str"]
    """<p>The description of the event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceScoreEventDetails:
    out: ServiceScoreEventDetails = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
