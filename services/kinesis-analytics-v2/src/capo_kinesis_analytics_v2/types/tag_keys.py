"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.tag_key

TagKeys: TypeAlias = list["capo_kinesis_analytics_v2.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeys) -> list:
    return list(value)
