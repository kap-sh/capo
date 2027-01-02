"""Generated from Smithy shape ``com.amazonaws.connect#ListUsersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.user_summary_list


class ListUsersResponse(TypedDict, closed=True):
    user_summary_list: NotRequired[
        "capo_connect.types.user_summary_list.UserSummaryList"
    ]
    """<p>Information about the users.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUsersResponse:
    out: ListUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserSummaryList") is not None:
        import capo_connect.types.user_summary_list

        out["user_summary_list"] = (
            capo_connect.types.user_summary_list._deserialize_json(
                data["UserSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
