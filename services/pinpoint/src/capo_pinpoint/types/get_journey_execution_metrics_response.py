"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetJourneyExecutionMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_execution_metrics_response


class GetJourneyExecutionMetricsResponse(TypedDict, closed=True):
    journey_execution_metrics_response: NotRequired[
        "capo_pinpoint.types.journey_execution_metrics_response.JourneyExecutionMetricsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetJourneyExecutionMetricsResponse:
    out: GetJourneyExecutionMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("JourneyExecutionMetricsResponse") is not None:
        import capo_pinpoint.types.journey_execution_metrics_response

        out["journey_execution_metrics_response"] = (
            capo_pinpoint.types.journey_execution_metrics_response._deserialize_json(
                data["JourneyExecutionMetricsResponse"]
            )
        )
    return out
