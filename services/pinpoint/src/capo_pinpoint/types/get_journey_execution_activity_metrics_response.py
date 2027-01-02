"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetJourneyExecutionActivityMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_execution_activity_metrics_response


class GetJourneyExecutionActivityMetricsResponse(TypedDict, closed=True):
    journey_execution_activity_metrics_response: NotRequired[
        "capo_pinpoint.types.journey_execution_activity_metrics_response.JourneyExecutionActivityMetricsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetJourneyExecutionActivityMetricsResponse:
    out: GetJourneyExecutionActivityMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("JourneyExecutionActivityMetricsResponse") is not None:
        import capo_pinpoint.types.journey_execution_activity_metrics_response

        out["journey_execution_activity_metrics_response"] = (
            capo_pinpoint.types.journey_execution_activity_metrics_response._deserialize_json(
                data["JourneyExecutionActivityMetricsResponse"]
            )
        )
    return out
