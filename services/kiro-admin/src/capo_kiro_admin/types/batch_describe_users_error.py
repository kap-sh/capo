"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeUsersError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.batch_describe_error_code
    import capo_kiro_admin.types.batch_describe_error_message
    import capo_kiro_admin.types.external_id


class BatchDescribeUsersError(TypedDict, closed=True):
    user_id: "capo_kiro_admin.types.external_id.ExternalId"
    """The requested user ID."""
    code: "capo_kiro_admin.types.batch_describe_error_code.BatchDescribeErrorCode"
    """Why the user wasn't described. `NOT_FOUND` means the external identity provider has no user with this ID. `INTERNAL_FAILURE` means the user couldn't be described this time; retry the request for this ID."""
    message: (
        "capo_kiro_admin.types.batch_describe_error_message.BatchDescribeErrorMessage"
    )
    """A description of why the user wasn't described."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchDescribeUsersError:
    out: BatchDescribeUsersError = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("code") is not None:
        import capo_kiro_admin.types.batch_describe_error_code

        out["code"] = (
            capo_kiro_admin.types.batch_describe_error_code._deserialize_aws_json_1_0(
                data["code"]
            )
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_kiro_admin.types.batch_describe_error_code.BatchDescribeErrorCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchDescribeUsersError:
    out: BatchDescribeUsersError = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("code") is not None:
        import capo_kiro_admin.types.batch_describe_error_code

        out["code"] = capo_kiro_admin.types.batch_describe_error_code._deserialize_cbor(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_kiro_admin.types.batch_describe_error_code.BatchDescribeErrorCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
