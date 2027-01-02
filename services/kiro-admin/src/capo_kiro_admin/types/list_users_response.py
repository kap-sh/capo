"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ListUsersResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.base64_encoded_pagination_token
    import capo_kiro_admin.types.users


class ListUsersResponse(TypedDict, closed=True):
    users: "capo_kiro_admin.types.users.Users"
    """The users in the external identity provider that is connected to the specified Kiro profile."""
    next_token: NotRequired[
        "capo_kiro_admin.types.base64_encoded_pagination_token.Base64EncodedPaginationToken"
    ]
    """The token to use in a later request to get the next page of results. Absent when there are no more results."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListUsersResponse:
    out: ListUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("users") is not None:
        import capo_kiro_admin.types.users

        out["users"] = capo_kiro_admin.types.users._deserialize_aws_json_1_0(
            data["users"]
        )
    else:
        out["users"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListUsersResponse:
    out: ListUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("users") is not None:
        import capo_kiro_admin.types.users

        out["users"] = capo_kiro_admin.types.users._deserialize_cbor(data["users"])
    else:
        out["users"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListUsersResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "users" in value:
        import capo_kiro_admin.types.users

        out["users"] = capo_kiro_admin.types.users._redact_sensitive(value["users"])
    return out
