"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBRecommendationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.recommended_action_update_list
    import capo_rds.types.string


class ModifyDBRecommendationMessage(TypedDict, closed=True):
    recommendation_id: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier of the recommendation to update.</p>"""
    locale: NotRequired["capo_rds.types.string.String"]
    """<p>The language of the modified recommendation.</p>"""
    status: NotRequired["capo_rds.types.string.String"]
    """<p>The recommendation status to update.</p> <p>Valid values:</p> <ul> <li> <p>active</p> </li> <li> <p>dismissed</p> </li> </ul>"""
    recommended_action_updates: NotRequired[
        "capo_rds.types.recommended_action_update_list.RecommendedActionUpdateList"
    ]
    """<p>The list of recommended action status to update. You can update multiple recommended actions at one time.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyDBRecommendationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "recommendation_id" in value:
        pairs.append((f"{key_prefix}RecommendationId", str(value["recommendation_id"])))
    if "locale" in value:
        pairs.append((f"{key_prefix}Locale", str(value["locale"])))
    if "status" in value:
        pairs.append((f"{key_prefix}Status", str(value["status"])))
    if "recommended_action_updates" in value:
        import capo_rds.types.recommended_action_update_list

        capo_rds.types.recommended_action_update_list._serialize_query(
            value["recommended_action_updates"],
            pairs,
            f"{key_prefix}RecommendedActionUpdates",
        )
