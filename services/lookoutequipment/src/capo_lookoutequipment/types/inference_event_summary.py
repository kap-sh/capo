"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#InferenceEventSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.event_duration_in_seconds
    import capo_lookoutequipment.types.inference_scheduler_arn
    import capo_lookoutequipment.types.inference_scheduler_name
    import capo_lookoutequipment.types.model_metrics
    import capo_lookoutequipment.types.timestamp


class InferenceEventSummary(TypedDict, closed=True):
    inference_scheduler_arn: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_arn.InferenceSchedulerArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the inference scheduler being used for the inference event. </p>"""
    inference_scheduler_name: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_name.InferenceSchedulerName"
    ]
    """<p>The name of the inference scheduler being used for the inference events. </p>"""
    event_start_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Indicates the starting time of an inference event. </p>"""
    event_end_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Indicates the ending time of an inference event. </p>"""
    diagnostics: NotRequired["capo_lookoutequipment.types.model_metrics.ModelMetrics"]
    """<p> An array which specifies the names and values of all sensors contributing to an inference event.</p>"""
    event_duration_in_seconds: NotRequired[
        "capo_lookoutequipment.types.event_duration_in_seconds.EventDurationInSeconds"
    ]
    """<p> Indicates the size of an inference event in seconds. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InferenceEventSummary:
    out: InferenceEventSummary = {}  # type: ignore[typeddict-item]
    if data.get("InferenceSchedulerArn") is not None:
        out["inference_scheduler_arn"] = data["InferenceSchedulerArn"]
    if data.get("InferenceSchedulerName") is not None:
        out["inference_scheduler_name"] = data["InferenceSchedulerName"]
    if data.get("EventStartTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["event_start_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["EventStartTime"]
            )
        )
    if data.get("EventEndTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["event_end_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["EventEndTime"]
            )
        )
    if data.get("Diagnostics") is not None:
        out["diagnostics"] = data["Diagnostics"]
    if data.get("EventDurationInSeconds") is not None:
        out["event_duration_in_seconds"] = data["EventDurationInSeconds"]
    return out
