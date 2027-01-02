"""Generated from Smithy shape ``com.amazonaws.qbusiness#ScoreAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.score_confidence


class ScoreAttributes(TypedDict, closed=True):
    score_confidence: NotRequired[
        "capo_qbusiness.types.score_confidence.ScoreConfidence"
    ]
    """<p>The confidence level of the relevance score.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScoreAttributes:
    out: ScoreAttributes = {}  # type: ignore[typeddict-item]
    if data.get("scoreConfidence") is not None:
        import capo_qbusiness.types.score_confidence

        out["score_confidence"] = (
            capo_qbusiness.types.score_confidence._deserialize_json(
                data["scoreConfidence"]
            )
        )
    return out
