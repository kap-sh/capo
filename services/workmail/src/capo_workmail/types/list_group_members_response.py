"""Generated from Smithy shape ``com.amazonaws.workmail#ListGroupMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.members
    import capo_workmail.types.next_token


class ListGroupMembersResponse(TypedDict, closed=True):
    members: NotRequired["capo_workmail.types.members.Members"]
    """<p>The members associated to the group.</p>"""
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. The first call does not contain any tokens.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGroupMembersResponse:
    out: ListGroupMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Members") is not None:
        import capo_workmail.types.members

        out["members"] = capo_workmail.types.members._deserialize_aws_json_1_1(
            data["Members"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
