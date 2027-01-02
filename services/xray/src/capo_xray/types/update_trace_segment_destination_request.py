"""Generated from Smithy shape ``com.amazonaws.xray#UpdateTraceSegmentDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.cloud_watch_logs_configuration
    import capo_xray.types.trace_segment_destination


class UpdateTraceSegmentDestinationRequest(TypedDict, closed=True):
    destination: NotRequired[
        "capo_xray.types.trace_segment_destination.TraceSegmentDestination"
    ]
    """<p> The configured destination of trace segments. </p>"""
    cloud_watch_logs_configuration: NotRequired[
        "capo_xray.types.cloud_watch_logs_configuration.CloudWatchLogsConfiguration"
    ]
    """<p> Specifies settings for the CloudWatch Logs log groups that X-Ray creates for Transaction Search. Specify this only when <code>Destination</code> is <code>CloudWatchLogs</code>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTraceSegmentDestinationRequest) -> dict:
    out: dict = {}
    if "destination" in value:
        import capo_xray.types.trace_segment_destination

        out["Destination"] = capo_xray.types.trace_segment_destination._serialize_json(
            value["destination"]
        )
    if "cloud_watch_logs_configuration" in value:
        import capo_xray.types.cloud_watch_logs_configuration

        out["CloudWatchLogsConfiguration"] = (
            capo_xray.types.cloud_watch_logs_configuration._serialize_json(
                value["cloud_watch_logs_configuration"]
            )
        )
    return out
