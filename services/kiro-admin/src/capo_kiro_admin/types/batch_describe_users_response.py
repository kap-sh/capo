"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeUsersResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.batch_describe_users_errors
    import capo_kiro_admin.types.users


class BatchDescribeUsersResponse(TypedDict, closed=True):
    users: "capo_kiro_admin.types.users.Users"
    """The users that were found."""
    errors: NotRequired[
        "capo_kiro_admin.types.batch_describe_users_errors.BatchDescribeUsersErrors"
    ]
    """The requested user IDs that weren't described, one entry for each ID with the reason. Each requested ID is in either `users` or `errors`. Empty when every user was described."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchDescribeUsersResponse:
    out: BatchDescribeUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("users") is not None:
        import capo_kiro_admin.types.users

        out["users"] = capo_kiro_admin.types.users._deserialize_aws_json_1_0(
            data["users"]
        )
    else:
        out["users"] = []
    if data.get("errors") is not None:
        import capo_kiro_admin.types.batch_describe_users_errors

        out["errors"] = (
            capo_kiro_admin.types.batch_describe_users_errors._deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchDescribeUsersResponse:
    out: BatchDescribeUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("users") is not None:
        import capo_kiro_admin.types.users

        out["users"] = capo_kiro_admin.types.users._deserialize_cbor(data["users"])
    else:
        out["users"] = []
    if data.get("errors") is not None:
        import capo_kiro_admin.types.batch_describe_users_errors

        out["errors"] = (
            capo_kiro_admin.types.batch_describe_users_errors._deserialize_cbor(
                data["errors"]
            )
        )
    return out


def _redact_sensitive(value: BatchDescribeUsersResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "users" in value:
        import capo_kiro_admin.types.users

        out["users"] = capo_kiro_admin.types.users._redact_sensitive(value["users"])
    return out
