"""Generated from Smithy shape ``com.amazonaws.macie2#ListInvitationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_invitation
    import capo_macie2.types.__string


class ListInvitationsResponse(TypedDict, closed=True):
    invitations: NotRequired[
        "capo_macie2.types.__list_of_invitation.__listOfInvitation"
    ]
    """<p>An array of objects, one for each invitation that was received by the account.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInvitationsResponse:
    out: ListInvitationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("invitations") is not None:
        import capo_macie2.types.__list_of_invitation

        out["invitations"] = capo_macie2.types.__list_of_invitation._deserialize_json(
            data["invitations"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
