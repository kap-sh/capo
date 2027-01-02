"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#StopContinuousExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.time_stamp


class StopContinuousExportResponse(TypedDict, closed=True):
    start_time: NotRequired[
        "capo_application_discovery_service.types.time_stamp.TimeStamp"
    ]
    """<p>Timestamp that represents when this continuous export started collecting data.</p>"""
    stop_time: NotRequired[
        "capo_application_discovery_service.types.time_stamp.TimeStamp"
    ]
    """<p>Timestamp that represents when this continuous export was stopped.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StopContinuousExportResponse:
    out: StopContinuousExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("startTime") is not None:
        import capo_application_discovery_service.types.time_stamp

        out["start_time"] = (
            capo_application_discovery_service.types.time_stamp._deserialize_aws_json_1_1(
                data["startTime"]
            )
        )
    if data.get("stopTime") is not None:
        import capo_application_discovery_service.types.time_stamp

        out["stop_time"] = (
            capo_application_discovery_service.types.time_stamp._deserialize_aws_json_1_1(
                data["stopTime"]
            )
        )
    return out
