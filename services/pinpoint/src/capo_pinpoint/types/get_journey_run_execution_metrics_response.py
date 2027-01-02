"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetJourneyRunExecutionMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_run_execution_metrics_response


class GetJourneyRunExecutionMetricsResponse(TypedDict, closed=True):
    journey_run_execution_metrics_response: NotRequired[
        "capo_pinpoint.types.journey_run_execution_metrics_response.JourneyRunExecutionMetricsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetJourneyRunExecutionMetricsResponse:
    out: GetJourneyRunExecutionMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("JourneyRunExecutionMetricsResponse") is not None:
        import capo_pinpoint.types.journey_run_execution_metrics_response

        out["journey_run_execution_metrics_response"] = (
            capo_pinpoint.types.journey_run_execution_metrics_response._deserialize_json(
                data["JourneyRunExecutionMetricsResponse"]
            )
        )
    return out
