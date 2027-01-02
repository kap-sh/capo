"""Generated from Smithy shape ``com.amazonaws.sagemaker#Stairs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.number_of_steps
    import capo_sagemaker.types.traffic_duration_in_seconds
    import capo_sagemaker.types.users_per_step


class Stairs(TypedDict, closed=True):
    duration_in_seconds: NotRequired[
        "capo_sagemaker.types.traffic_duration_in_seconds.TrafficDurationInSeconds"
    ]
    """<p>Defines how long each traffic step should be.</p>"""
    number_of_steps: NotRequired["capo_sagemaker.types.number_of_steps.NumberOfSteps"]
    """<p>Specifies how many steps to perform during traffic.</p>"""
    users_per_step: NotRequired["capo_sagemaker.types.users_per_step.UsersPerStep"]
    """<p>Specifies how many new users to spawn in each step.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Stairs) -> dict:
    out: dict = {}
    if "duration_in_seconds" in value:
        out["DurationInSeconds"] = value["duration_in_seconds"]
    if "number_of_steps" in value:
        out["NumberOfSteps"] = value["number_of_steps"]
    if "users_per_step" in value:
        out["UsersPerStep"] = value["users_per_step"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Stairs:
    out: Stairs = {}  # type: ignore[typeddict-item]
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = data["DurationInSeconds"]
    if data.get("NumberOfSteps") is not None:
        out["number_of_steps"] = data["NumberOfSteps"]
    if data.get("UsersPerStep") is not None:
        out["users_per_step"] = data["UsersPerStep"]
    return out
