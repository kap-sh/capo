"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeUsersErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.batch_describe_users_error

BatchDescribeUsersErrors: TypeAlias = list[
    "capo_kiro_admin.types.batch_describe_users_error.BatchDescribeUsersError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchDescribeUsersErrors:
    import capo_kiro_admin.types.batch_describe_users_error

    out: BatchDescribeUsersErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kiro_admin.types.batch_describe_users_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchDescribeUsersErrors:
    import capo_kiro_admin.types.batch_describe_users_error

    out: BatchDescribeUsersErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kiro_admin.types.batch_describe_users_error._deserialize_cbor(item)
        )
    return out
