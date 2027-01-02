"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#ListConnectInstanceIntegrationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_id
    import capo_connectcampaignsv2.types.max_results
    import capo_connectcampaignsv2.types.next_token


class ListConnectInstanceIntegrationsRequest(TypedDict, closed=True):
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    max_results: NotRequired["capo_connectcampaignsv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_connectcampaignsv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListConnectInstanceIntegrationsRequest) -> dict:
    out: dict = {}
    return out
