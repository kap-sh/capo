"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListEngagementsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_summary_list


class ListEngagementsResponse(TypedDict, closed=True):
    engagement_summary_list: "capo_partnercentral_selling.types.engagement_summary_list.EngagementSummaryList"
    """<p>An array of engagement summary objects.</p>"""
    next_token: NotRequired["str"]
    """<p>The token to retrieve the next set of results. This field will be null if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListEngagementsResponse:
    out: ListEngagementsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EngagementSummaryList") is not None:
        import capo_partnercentral_selling.types.engagement_summary_list

        out["engagement_summary_list"] = (
            capo_partnercentral_selling.types.engagement_summary_list._deserialize_aws_json_1_0(
                data["EngagementSummaryList"]
            )
        )
    else:
        out["engagement_summary_list"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListEngagementsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "engagement_summary_list" in value:
        import capo_partnercentral_selling.types.engagement_summary_list

        out["engagement_summary_list"] = (
            capo_partnercentral_selling.types.engagement_summary_list._redact_sensitive(
                value["engagement_summary_list"]
            )
        )
    return out
