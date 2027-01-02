"""Generated from Smithy shape ``com.amazonaws.appstream#DescribeUsersResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.string
    import capo_appstream.types.user_list


class DescribeUsersResult(TypedDict, closed=True):
    users: NotRequired["capo_appstream.types.user_list.UserList"]
    """<p>Information about users in the user pool.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeUsersResult:
    out: DescribeUsersResult = {}  # type: ignore[typeddict-item]
    if data.get("Users") is not None:
        import capo_appstream.types.user_list

        out["users"] = capo_appstream.types.user_list._deserialize_aws_json_1_1(
            data["Users"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeUsersResult:
    out: DescribeUsersResult = {}  # type: ignore[typeddict-item]
    if data.get("Users") is not None:
        import capo_appstream.types.user_list

        out["users"] = capo_appstream.types.user_list._deserialize_cbor(data["Users"])
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: DescribeUsersResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "users" in value:
        import capo_appstream.types.user_list

        out["users"] = capo_appstream.types.user_list._redact_sensitive(value["users"])
    return out
