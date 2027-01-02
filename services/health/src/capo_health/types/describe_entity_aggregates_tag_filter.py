"""Generated from Smithy shape ``com.amazonaws.health#DescribeEntityAggregatesTagFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.describe_entity_aggregates_tag_value_list
    import capo_health.types.tag_filter_key

DescribeEntityAggregatesTagFilter: TypeAlias = dict[
    "capo_health.types.tag_filter_key.TagFilterKey",
    "capo_health.types.describe_entity_aggregates_tag_value_list.DescribeEntityAggregatesTagValueList",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    input_to_serialize: DescribeEntityAggregatesTagFilter,
) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_health.types.describe_entity_aggregates_tag_value_list

        out[key] = (
            capo_health.types.describe_entity_aggregates_tag_value_list._serialize_aws_json_1_1(
                value
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: DescribeEntityAggregatesTagFilter) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_health.types.describe_entity_aggregates_tag_value_list

        out[key] = (
            capo_health.types.describe_entity_aggregates_tag_value_list._serialize_cbor(
                value
            )
        )
    return out
