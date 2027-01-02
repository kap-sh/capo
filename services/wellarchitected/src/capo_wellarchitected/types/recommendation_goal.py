"""Generated from Smithy shape ``com.amazonaws.wellarchitected#RecommendationGoal``."""

from typing_extensions import TypedDict


class RecommendationGoal(TypedDict, closed=True):
    title: "str"
    """<p>The title of the goal associated with the recommendation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationGoal:
    out: RecommendationGoal = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    return out
