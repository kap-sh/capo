"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeGroupsError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.batch_describe_error_code
    import capo_kiro_admin.types.batch_describe_error_message
    import capo_kiro_admin.types.external_id


class BatchDescribeGroupsError(TypedDict, closed=True):
    group_id: "capo_kiro_admin.types.external_id.ExternalId"
    """The requested group ID."""
    code: "capo_kiro_admin.types.batch_describe_error_code.BatchDescribeErrorCode"
    """Why the group wasn't described. `NOT_FOUND` means the external identity provider has no group with this ID. `INTERNAL_FAILURE` means the group couldn't be described this time; retry the request for this ID."""
    message: (
        "capo_kiro_admin.types.batch_describe_error_message.BatchDescribeErrorMessage"
    )
    """A description of why the group wasn't described."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchDescribeGroupsError:
    out: BatchDescribeGroupsError = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    else:
        out["group_id"] = ""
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
def _deserialize_cbor(data: dict) -> BatchDescribeGroupsError:
    out: BatchDescribeGroupsError = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    else:
        out["group_id"] = ""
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
