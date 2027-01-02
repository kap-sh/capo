"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeEventsDetectionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.events_detection_job_properties


class DescribeEventsDetectionJobResponse(TypedDict, closed=True):
    events_detection_job_properties: NotRequired[
        "capo_comprehend.types.events_detection_job_properties.EventsDetectionJobProperties"
    ]
    """<p>An object that contains the properties associated with an event detection job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEventsDetectionJobResponse:
    out: DescribeEventsDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventsDetectionJobProperties") is not None:
        import capo_comprehend.types.events_detection_job_properties

        out["events_detection_job_properties"] = (
            capo_comprehend.types.events_detection_job_properties._deserialize_aws_json_1_1(
                data["EventsDetectionJobProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeEventsDetectionJobResponse:
    out: DescribeEventsDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventsDetectionJobProperties") is not None:
        import capo_comprehend.types.events_detection_job_properties

        out["events_detection_job_properties"] = (
            capo_comprehend.types.events_detection_job_properties._deserialize_cbor(
                data["EventsDetectionJobProperties"]
            )
        )
    return out
