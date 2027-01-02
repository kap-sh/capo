"""Generated from Smithy shape ``com.amazonaws.geoplaces#MatchScoreDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_places.types.component_match_scores
    import capo_geo_places.types.match_score


class MatchScoreDetails(TypedDict, closed=True):
    overall: "capo_geo_places.types.match_score.MatchScore"
    """<p>Indicates how well the entire input matches the returned. It is equal to 1 if all input tokens are recognized and matched.</p>"""
    components: NotRequired[
        "capo_geo_places.types.component_match_scores.ComponentMatchScores"
    ]
    """<p>Indicates how well the component input matches the returned. It is equal to 1 if all input tokens are recognized and matched.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MatchScoreDetails:
    out: MatchScoreDetails = {}  # type: ignore[typeddict-item]
    if data.get("Overall") is not None:
        out["overall"] = float(data["Overall"])
    else:
        out["overall"] = 0
    if data.get("Components") is not None:
        import capo_geo_places.types.component_match_scores

        out["components"] = (
            capo_geo_places.types.component_match_scores._deserialize_json(
                data["Components"]
            )
        )
    return out
