"""Generated from Smithy shape ``com.amazonaws.securityhub#ListMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.member_list
    import capo_securityhub.types.non_empty_string


class ListMembersResponse(TypedDict, closed=True):
    members: NotRequired["capo_securityhub.types.member_list.MemberList"]
    """<p>Member details returned by the operation.</p>"""
    next_token: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The pagination token to use to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMembersResponse:
    out: ListMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Members") is not None:
        import capo_securityhub.types.member_list

        out["members"] = capo_securityhub.types.member_list._deserialize_json(
            data["Members"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
