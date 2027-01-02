"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetCampaignDateRangeKpiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.campaign_date_range_kpi_response


class GetCampaignDateRangeKpiResponse(TypedDict, closed=True):
    campaign_date_range_kpi_response: NotRequired[
        "capo_pinpoint.types.campaign_date_range_kpi_response.CampaignDateRangeKpiResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCampaignDateRangeKpiResponse:
    out: GetCampaignDateRangeKpiResponse = {}  # type: ignore[typeddict-item]
    if data.get("CampaignDateRangeKpiResponse") is not None:
        import capo_pinpoint.types.campaign_date_range_kpi_response

        out["campaign_date_range_kpi_response"] = (
            capo_pinpoint.types.campaign_date_range_kpi_response._deserialize_json(
                data["CampaignDateRangeKpiResponse"]
            )
        )
    return out
