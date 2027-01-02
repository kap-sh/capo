"""Generated from Smithy shape ``com.amazonaws.qconnect#RankingData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.relevance_level
    import capo_qconnect.types.relevance_score


class RankingData(TypedDict, closed=True):
    relevance_score: "capo_qconnect.types.relevance_score.RelevanceScore"
    """<p>The relevance level of the recommendation.</p>"""
    relevance_level: NotRequired["capo_qconnect.types.relevance_level.RelevanceLevel"]
    """<p>The relevance score of the content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RankingData:
    out: RankingData = {}  # type: ignore[typeddict-item]
    if data.get("relevanceScore") is not None:
        out["relevance_score"] = float(data["relevanceScore"])
    else:
        out["relevance_score"] = 0
    if data.get("relevanceLevel") is not None:
        out["relevance_level"] = data["relevanceLevel"]
    return out
