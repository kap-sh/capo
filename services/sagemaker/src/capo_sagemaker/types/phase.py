"""Generated from Smithy shape ``com.amazonaws.sagemaker#Phase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.initial_number_of_users
    import capo_sagemaker.types.spawn_rate
    import capo_sagemaker.types.traffic_duration_in_seconds


class Phase(TypedDict, closed=True):
    initial_number_of_users: NotRequired[
        "capo_sagemaker.types.initial_number_of_users.InitialNumberOfUsers"
    ]
    """<p>Specifies how many concurrent users to start with. The value should be between 1 and 3.</p>"""
    spawn_rate: NotRequired["capo_sagemaker.types.spawn_rate.SpawnRate"]
    """<p>Specified how many new users to spawn in a minute.</p>"""
    duration_in_seconds: NotRequired[
        "capo_sagemaker.types.traffic_duration_in_seconds.TrafficDurationInSeconds"
    ]
    """<p>Specifies how long a traffic phase should be. For custom load tests, the value should be between 120 and 3600. This value should not exceed <code>JobDurationInSeconds</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Phase) -> dict:
    out: dict = {}
    if "initial_number_of_users" in value:
        out["InitialNumberOfUsers"] = value["initial_number_of_users"]
    if "spawn_rate" in value:
        out["SpawnRate"] = value["spawn_rate"]
    if "duration_in_seconds" in value:
        out["DurationInSeconds"] = value["duration_in_seconds"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Phase:
    out: Phase = {}  # type: ignore[typeddict-item]
    if data.get("InitialNumberOfUsers") is not None:
        out["initial_number_of_users"] = data["InitialNumberOfUsers"]
    if data.get("SpawnRate") is not None:
        out["spawn_rate"] = data["SpawnRate"]
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = data["DurationInSeconds"]
    return out
