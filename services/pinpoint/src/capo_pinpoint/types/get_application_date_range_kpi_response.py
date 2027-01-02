"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetApplicationDateRangeKpiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.application_date_range_kpi_response


class GetApplicationDateRangeKpiResponse(TypedDict, closed=True):
    application_date_range_kpi_response: NotRequired[
        "capo_pinpoint.types.application_date_range_kpi_response.ApplicationDateRangeKpiResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetApplicationDateRangeKpiResponse:
    out: GetApplicationDateRangeKpiResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationDateRangeKpiResponse") is not None:
        import capo_pinpoint.types.application_date_range_kpi_response

        out["application_date_range_kpi_response"] = (
            capo_pinpoint.types.application_date_range_kpi_response._deserialize_json(
                data["ApplicationDateRangeKpiResponse"]
            )
        )
    return out
