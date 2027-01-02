"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.tag_key

TagKeys: TypeAlias = list["capo_timestream_influxdb.types.tag_key.TagKey"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagKeys) -> list:
    return list(value)
