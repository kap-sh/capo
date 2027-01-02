"""Generated from Smithy shape ``com.amazonaws.detective#ListInvitationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.member_detail_list
    import capo_detective.types.pagination_token


class ListInvitationsResponse(TypedDict, closed=True):
    invitations: NotRequired["capo_detective.types.member_detail_list.MemberDetailList"]
    """<p>The list of behavior graphs for which the member account has open or accepted invitations.</p>"""
    next_token: NotRequired["capo_detective.types.pagination_token.PaginationToken"]
    """<p>If there are more behavior graphs remaining in the results, then this is the pagination token to use to request the next page of behavior graphs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInvitationsResponse:
    out: ListInvitationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Invitations") is not None:
        import capo_detective.types.member_detail_list

        out["invitations"] = capo_detective.types.member_detail_list._deserialize_json(
            data["Invitations"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListInvitationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "invitations" in value:
        import capo_detective.types.member_detail_list

        out["invitations"] = capo_detective.types.member_detail_list._redact_sensitive(
            value["invitations"]
        )
    return out
