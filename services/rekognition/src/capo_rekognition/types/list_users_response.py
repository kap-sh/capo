"""Generated from Smithy shape ``com.amazonaws.rekognition#ListUsersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.pagination_token
    import capo_rekognition.types.user_list


class ListUsersResponse(TypedDict, closed=True):
    users: NotRequired["capo_rekognition.types.user_list.UserList"]
    """<p>List of UsersID associated with the specified collection.</p>"""
    next_token: NotRequired["capo_rekognition.types.pagination_token.PaginationToken"]
    """<p>A pagination token to be used with the subsequent request if the response is truncated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListUsersResponse:
    out: ListUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Users") is not None:
        import capo_rekognition.types.user_list

        out["users"] = capo_rekognition.types.user_list._deserialize_aws_json_1_1(
            data["Users"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
