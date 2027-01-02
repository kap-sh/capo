"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListInvitationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.invitation_list
    import capo_managedblockchain.types.pagination_token


class ListInvitationsOutput(TypedDict, closed=True):
    invitations: NotRequired[
        "capo_managedblockchain.types.invitation_list.InvitationList"
    ]
    """<p>The invitations for the network.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInvitationsOutput:
    out: ListInvitationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Invitations") is not None:
        import capo_managedblockchain.types.invitation_list

        out["invitations"] = (
            capo_managedblockchain.types.invitation_list._deserialize_json(
                data["Invitations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
