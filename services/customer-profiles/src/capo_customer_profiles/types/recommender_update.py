"""Generated from Smithy shape ``com.amazonaws.customerprofiles#RecommenderUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.recommender_config
    import capo_customer_profiles.types.recommender_status
    import capo_customer_profiles.types.recommender_version_name
    import capo_customer_profiles.types.timestamp


class RecommenderUpdate(TypedDict, closed=True):
    recommender_config: NotRequired[
        "capo_customer_profiles.types.recommender_config.RecommenderConfig"
    ]
    """<p>The updated configuration settings applied to the recommender during this update.</p>"""
    status: NotRequired[
        "capo_customer_profiles.types.recommender_status.RecommenderStatus"
    ]
    """<p>The current status of the recommender update operation.</p>"""
    created_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp when this recommender update was initiated.</p>"""
    last_updated_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp of when the recommender was edited.</p>"""
    failure_reason: NotRequired["str"]
    """<p>If the update operation failed, provides the reason for the failure.</p>"""
    recommender_version_name: NotRequired[
        "capo_customer_profiles.types.recommender_version_name.RecommenderVersionName"
    ]
    """<p>The name of the recommender version associated with this update operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommenderUpdate:
    out: RecommenderUpdate = {}  # type: ignore[typeddict-item]
    if data.get("RecommenderConfig") is not None:
        import capo_customer_profiles.types.recommender_config

        out["recommender_config"] = (
            capo_customer_profiles.types.recommender_config._deserialize_json(
                data["RecommenderConfig"]
            )
        )
    if data.get("Status") is not None:
        import capo_customer_profiles.types.recommender_status

        out["status"] = (
            capo_customer_profiles.types.recommender_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["created_at"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["last_updated_at"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["LastUpdatedAt"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("RecommenderVersionName") is not None:
        out["recommender_version_name"] = data["RecommenderVersionName"]
    return out
