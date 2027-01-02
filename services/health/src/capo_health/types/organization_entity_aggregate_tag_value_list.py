"""Generated from Smithy shape ``com.amazonaws.health#OrganizationEntityAggregateTagValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.tag_filter_value

OrganizationEntityAggregateTagValueList: TypeAlias = list[
    "capo_health.types.tag_filter_value.TagFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationEntityAggregateTagValueList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationEntityAggregateTagValueList) -> list:
    return list(value)
