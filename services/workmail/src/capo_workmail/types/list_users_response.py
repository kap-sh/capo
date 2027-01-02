"""Generated from Smithy shape ``com.amazonaws.workmail#ListUsersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.next_token
    import capo_workmail.types.users


class ListUsersResponse(TypedDict, closed=True):
    users: NotRequired["capo_workmail.types.users.Users"]
    """<p>The overview of users for an organization.</p>"""
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p> The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListUsersResponse:
    out: ListUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Users") is not None:
        import capo_workmail.types.users

        out["users"] = capo_workmail.types.users._deserialize_aws_json_1_1(
            data["Users"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
