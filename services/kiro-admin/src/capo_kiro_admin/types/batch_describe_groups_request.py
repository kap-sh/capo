"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.external_ids
    import capo_kiro_admin.types.profile_arn


class BatchDescribeGroupsRequest(TypedDict, closed=True):
    profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn"
    """The Amazon Resource Name (ARN) of your Kiro profile."""
    group_ids: "capo_kiro_admin.types.external_ids.ExternalIds"
    """The IDs of the groups to describe, up to 50."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchDescribeGroupsRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    import capo_kiro_admin.types.external_ids

    out["groupIds"] = capo_kiro_admin.types.external_ids._serialize_aws_json_1_0(
        value["group_ids"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchDescribeGroupsRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    import capo_kiro_admin.types.external_ids

    out["groupIds"] = capo_kiro_admin.types.external_ids._serialize_cbor(
        value["group_ids"]
    )
    return out
