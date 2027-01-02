"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeGroupsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.batch_describe_groups_error

BatchDescribeGroupsErrors: TypeAlias = list[
    "capo_kiro_admin.types.batch_describe_groups_error.BatchDescribeGroupsError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchDescribeGroupsErrors:
    import capo_kiro_admin.types.batch_describe_groups_error

    out: BatchDescribeGroupsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kiro_admin.types.batch_describe_groups_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchDescribeGroupsErrors:
    import capo_kiro_admin.types.batch_describe_groups_error

    out: BatchDescribeGroupsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kiro_admin.types.batch_describe_groups_error._deserialize_cbor(item)
        )
    return out
