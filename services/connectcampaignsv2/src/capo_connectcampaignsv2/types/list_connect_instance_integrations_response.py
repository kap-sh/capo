"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#ListConnectInstanceIntegrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.integration_summary_list
    import capo_connectcampaignsv2.types.next_token


class ListConnectInstanceIntegrationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connectcampaignsv2.types.next_token.NextToken"]
    integration_summary_list: NotRequired[
        "capo_connectcampaignsv2.types.integration_summary_list.IntegrationSummaryList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectInstanceIntegrationsResponse:
    out: ListConnectInstanceIntegrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("integrationSummaryList") is not None:
        import capo_connectcampaignsv2.types.integration_summary_list

        out["integration_summary_list"] = (
            capo_connectcampaignsv2.types.integration_summary_list._deserialize_json(
                data["integrationSummaryList"]
            )
        )
    return out
