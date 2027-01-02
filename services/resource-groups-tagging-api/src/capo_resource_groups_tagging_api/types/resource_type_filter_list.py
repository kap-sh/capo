"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#ResourceTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.amazon_resource_type

ResourceTypeFilterList: TypeAlias = list[
    "capo_resource_groups_tagging_api.types.amazon_resource_type.AmazonResourceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceTypeFilterList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceTypeFilterList) -> list:
    return list(value)
