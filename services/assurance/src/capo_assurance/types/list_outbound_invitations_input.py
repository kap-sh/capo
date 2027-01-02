"""Generated from Smithy shape ``com.amazonaws.assurance#ListOutboundInvitationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.invitation_status
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token


class ListOutboundInvitationsInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    status: NotRequired["capo_assurance.types.invitation_status.InvitationStatus"]
    """<p>The lifecycle state to filter results by. When specified, the operation returns only invitations in this state.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListOutboundInvitationsInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "status" in value:
        import capo_assurance.types.invitation_status

        out["status"] = capo_assurance.types.invitation_status._serialize_cbor(
            value["status"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
