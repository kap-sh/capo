"""Generated from Smithy shape ``com.amazonaws.xray#UpdateTraceSegmentDestinationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.trace_segment_destination
    import capo_xray.types.trace_segment_destination_status


class UpdateTraceSegmentDestinationResult(TypedDict, closed=True):
    destination: NotRequired[
        "capo_xray.types.trace_segment_destination.TraceSegmentDestination"
    ]
    """<p> The destination of the trace segments. </p>"""
    status: NotRequired[
        "capo_xray.types.trace_segment_destination_status.TraceSegmentDestinationStatus"
    ]
    """<p> The status of the update. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateTraceSegmentDestinationResult:
    out: UpdateTraceSegmentDestinationResult = {}  # type: ignore[typeddict-item]
    if data.get("Destination") is not None:
        import capo_xray.types.trace_segment_destination

        out["destination"] = (
            capo_xray.types.trace_segment_destination._deserialize_json(
                data["Destination"]
            )
        )
    if data.get("Status") is not None:
        import capo_xray.types.trace_segment_destination_status

        out["status"] = (
            capo_xray.types.trace_segment_destination_status._deserialize_json(
                data["Status"]
            )
        )
    return out
