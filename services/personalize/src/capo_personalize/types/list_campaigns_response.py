"""Generated from Smithy shape ``com.amazonaws.personalize#ListCampaignsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.campaigns
    import capo_personalize.types.next_token


class ListCampaignsResponse(TypedDict, closed=True):
    campaigns: NotRequired["capo_personalize.types.campaigns.Campaigns"]
    """<p>A list of the campaigns.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of campaigns (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCampaignsResponse:
    out: ListCampaignsResponse = {}  # type: ignore[typeddict-item]
    if data.get("campaigns") is not None:
        import capo_personalize.types.campaigns

        out["campaigns"] = capo_personalize.types.campaigns._deserialize_aws_json_1_1(
            data["campaigns"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
