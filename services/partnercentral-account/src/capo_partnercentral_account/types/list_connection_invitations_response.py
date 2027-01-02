"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListConnectionInvitationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.connection_invitation_summary_list
    import capo_partnercentral_account.types.next_token


class ListConnectionInvitationsResponse(TypedDict, closed=True):
    connection_invitation_summaries: "capo_partnercentral_account.types.connection_invitation_summary_list.ConnectionInvitationSummaryList"
    """<p>A list of connection invitation summaries matching the specified criteria.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for retrieving the next page of results if more results are available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListConnectionInvitationsResponse:
    out: ListConnectionInvitationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionInvitationSummaries") is not None:
        import capo_partnercentral_account.types.connection_invitation_summary_list

        out["connection_invitation_summaries"] = (
            capo_partnercentral_account.types.connection_invitation_summary_list._deserialize_aws_json_1_0(
                data["ConnectionInvitationSummaries"]
            )
        )
    else:
        out["connection_invitation_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
