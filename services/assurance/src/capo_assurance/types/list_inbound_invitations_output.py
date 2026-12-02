"""Generated from Smithy shape ``com.amazonaws.assurance#ListInboundInvitationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.inbound_invitation_summary_list
    import capo_assurance.types.pagination_token


class ListInboundInvitationsOutput(TypedDict, closed=True):
    invitation_summaries: "capo_assurance.types.inbound_invitation_summary_list.InboundInvitationSummaryList"
    """<p>The invitations addressed to your account, for this page of results.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListInboundInvitationsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.inbound_invitation_summary_list

    out["invitationSummaries"] = (
        capo_assurance.types.inbound_invitation_summary_list.serialize_cbor(
            value["invitation_summaries"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListInboundInvitationsOutput:
    out: ListInboundInvitationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("invitationSummaries") is not None:
        import capo_assurance.types.inbound_invitation_summary_list

        out["invitation_summaries"] = (
            capo_assurance.types.inbound_invitation_summary_list.deserialize_cbor(
                data["invitationSummaries"]
            )
        )
    else:
        out["invitation_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
