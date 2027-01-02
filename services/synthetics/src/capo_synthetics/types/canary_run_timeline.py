"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryRunTimeline``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.timestamp


class CanaryRunTimeline(TypedDict, closed=True):
    started: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The start time of the run.</p>"""
    completed: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The end time of the run.</p>"""
    metric_timestamp_for_run_and_retries: NotRequired[
        "capo_synthetics.types.timestamp.Timestamp"
    ]
    """<p>The time at which the metrics will be generated for this run or retries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CanaryRunTimeline:
    out: CanaryRunTimeline = {}  # type: ignore[typeddict-item]
    if data.get("Started") is not None:
        import capo_synthetics.types.timestamp

        out["started"] = capo_synthetics.types.timestamp._deserialize_json(
            data["Started"]
        )
    if data.get("Completed") is not None:
        import capo_synthetics.types.timestamp

        out["completed"] = capo_synthetics.types.timestamp._deserialize_json(
            data["Completed"]
        )
    if data.get("MetricTimestampForRunAndRetries") is not None:
        import capo_synthetics.types.timestamp

        out["metric_timestamp_for_run_and_retries"] = (
            capo_synthetics.types.timestamp._deserialize_json(
                data["MetricTimestampForRunAndRetries"]
            )
        )
    return out
