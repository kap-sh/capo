"""Generated from Smithy shape ``com.amazonaws.sesv2#HealthIssue``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.health_score
    import capo_sesv2.types.recommendation_id_list
    import capo_sesv2.types.recommendation_title


class HealthIssue(TypedDict, closed=True):
    title: "capo_sesv2.types.recommendation_title.RecommendationTitle"
    """<p>The problem, in one line.</p>"""
    points: "capo_sesv2.types.health_score.HealthScore"
    """<p>The number of points this issue deducts from the vital's score.</p>"""
    recommendation_ids: "capo_sesv2.types.recommendation_id_list.RecommendationIdList"
    """<p>Up to 100 IDs of the recommendations that address this problem, one for each affected resource. <code>ListRecommendations</code> with the <code>VITAL</code> and <code>STATUS</code> filters returns all matching recommendations for the vital, including recommendations for other issues.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: HealthIssue) -> dict:
    out: dict = {}
    out["Title"] = value["title"]
    out["Points"] = value["points"]
    import capo_sesv2.types.recommendation_id_list

    out["RecommendationIds"] = capo_sesv2.types.recommendation_id_list.serialize_json(
        value["recommendation_ids"]
    )
    return out


def deserialize_json(data: dict) -> HealthIssue:
    out: HealthIssue = {}  # type: ignore[typeddict-item]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    else:
        out["title"] = ""
    if data.get("Points") is not None:
        out["points"] = data["Points"]
    else:
        out["points"] = 0
    if data.get("RecommendationIds") is not None:
        import capo_sesv2.types.recommendation_id_list

        out["recommendation_ids"] = (
            capo_sesv2.types.recommendation_id_list.deserialize_json(
                data["RecommendationIds"]
            )
        )
    else:
        out["recommendation_ids"] = []
    return out
