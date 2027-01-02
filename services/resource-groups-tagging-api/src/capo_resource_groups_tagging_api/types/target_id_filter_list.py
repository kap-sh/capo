"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#TargetIdFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.target_id

TargetIdFilterList: TypeAlias = list[
    "capo_resource_groups_tagging_api.types.target_id.TargetId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetIdFilterList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetIdFilterList) -> list:
    return list(value)
