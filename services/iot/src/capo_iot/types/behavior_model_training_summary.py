"""Generated from Smithy shape ``com.amazonaws.iot#BehaviorModelTrainingSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.behavior_name
    import capo_iot.types.data_collection_percentage
    import capo_iot.types.model_status
    import capo_iot.types.security_profile_name
    import capo_iot.types.timestamp


class BehaviorModelTrainingSummary(TypedDict, closed=True):
    security_profile_name: NotRequired[
        "capo_iot.types.security_profile_name.SecurityProfileName"
    ]
    """<p> The name of the security profile. </p>"""
    behavior_name: NotRequired["capo_iot.types.behavior_name.BehaviorName"]
    """<p> The name of the behavior. </p>"""
    training_data_collection_start_date: NotRequired[
        "capo_iot.types.timestamp.Timestamp"
    ]
    """<p> The date a training model started collecting data. </p>"""
    model_status: NotRequired["capo_iot.types.model_status.ModelStatus"]
    """<p> The status of the behavior model. </p>"""
    datapoints_collection_percentage: NotRequired[
        "capo_iot.types.data_collection_percentage.DataCollectionPercentage"
    ]
    """<p> The percentage of datapoints collected. </p>"""
    last_model_refresh_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p> The date the model was last refreshed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BehaviorModelTrainingSummary:
    out: BehaviorModelTrainingSummary = {}  # type: ignore[typeddict-item]
    if data.get("securityProfileName") is not None:
        out["security_profile_name"] = data["securityProfileName"]
    if data.get("behaviorName") is not None:
        out["behavior_name"] = data["behaviorName"]
    if data.get("trainingDataCollectionStartDate") is not None:
        import capo_iot.types.timestamp

        out["training_data_collection_start_date"] = (
            capo_iot.types.timestamp._deserialize_json(
                data["trainingDataCollectionStartDate"]
            )
        )
    if data.get("modelStatus") is not None:
        import capo_iot.types.model_status

        out["model_status"] = capo_iot.types.model_status._deserialize_json(
            data["modelStatus"]
        )
    if data.get("datapointsCollectionPercentage") is not None:
        out["datapoints_collection_percentage"] = float(
            data["datapointsCollectionPercentage"]
        )
    if data.get("lastModelRefreshDate") is not None:
        import capo_iot.types.timestamp

        out["last_model_refresh_date"] = capo_iot.types.timestamp._deserialize_json(
            data["lastModelRefreshDate"]
        )
    return out
