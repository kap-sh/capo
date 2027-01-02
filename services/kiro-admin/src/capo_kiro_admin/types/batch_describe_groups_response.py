"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.batch_describe_groups_errors
    import capo_kiro_admin.types.groups


class BatchDescribeGroupsResponse(TypedDict, closed=True):
    groups: "capo_kiro_admin.types.groups.Groups"
    """The groups that were found."""
    errors: NotRequired[
        "capo_kiro_admin.types.batch_describe_groups_errors.BatchDescribeGroupsErrors"
    ]
    """The requested group IDs that weren't described, one entry for each ID with the reason. Each requested ID is in either `groups` or `errors`. Empty when every group was described."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchDescribeGroupsResponse:
    out: BatchDescribeGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("groups") is not None:
        import capo_kiro_admin.types.groups

        out["groups"] = capo_kiro_admin.types.groups._deserialize_aws_json_1_0(
            data["groups"]
        )
    else:
        out["groups"] = []
    if data.get("errors") is not None:
        import capo_kiro_admin.types.batch_describe_groups_errors

        out["errors"] = (
            capo_kiro_admin.types.batch_describe_groups_errors._deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchDescribeGroupsResponse:
    out: BatchDescribeGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("groups") is not None:
        import capo_kiro_admin.types.groups

        out["groups"] = capo_kiro_admin.types.groups._deserialize_cbor(data["groups"])
    else:
        out["groups"] = []
    if data.get("errors") is not None:
        import capo_kiro_admin.types.batch_describe_groups_errors

        out["errors"] = (
            capo_kiro_admin.types.batch_describe_groups_errors._deserialize_cbor(
                data["errors"]
            )
        )
    return out
