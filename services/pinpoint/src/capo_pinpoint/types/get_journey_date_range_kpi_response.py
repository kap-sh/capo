"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetJourneyDateRangeKpiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.journey_date_range_kpi_response


class GetJourneyDateRangeKpiResponse(TypedDict, closed=True):
    journey_date_range_kpi_response: NotRequired[
        "capo_pinpoint.types.journey_date_range_kpi_response.JourneyDateRangeKpiResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetJourneyDateRangeKpiResponse:
    out: GetJourneyDateRangeKpiResponse = {}  # type: ignore[typeddict-item]
    if data.get("JourneyDateRangeKpiResponse") is not None:
        import capo_pinpoint.types.journey_date_range_kpi_response

        out["journey_date_range_kpi_response"] = (
            capo_pinpoint.types.journey_date_range_kpi_response._deserialize_json(
                data["JourneyDateRangeKpiResponse"]
            )
        )
    return out
