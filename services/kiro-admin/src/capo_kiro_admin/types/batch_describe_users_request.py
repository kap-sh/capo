"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeUsersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.external_ids
    import capo_kiro_admin.types.profile_arn


class BatchDescribeUsersRequest(TypedDict, closed=True):
    profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn"
    """The Amazon Resource Name (ARN) of your Kiro profile."""
    user_ids: "capo_kiro_admin.types.external_ids.ExternalIds"
    """The IDs of the users to describe, up to 50."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchDescribeUsersRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    import capo_kiro_admin.types.external_ids

    out["userIds"] = capo_kiro_admin.types.external_ids._serialize_aws_json_1_0(
        value["user_ids"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchDescribeUsersRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    import capo_kiro_admin.types.external_ids

    out["userIds"] = capo_kiro_admin.types.external_ids._serialize_cbor(
        value["user_ids"]
    )
    return out
