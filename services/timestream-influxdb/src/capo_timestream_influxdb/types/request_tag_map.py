"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#RequestTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.tag_key
    import capo_timestream_influxdb.types.tag_value

RequestTagMap: TypeAlias = dict[
    "capo_timestream_influxdb.types.tag_key.TagKey",
    "capo_timestream_influxdb.types.tag_value.TagValue",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: RequestTagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
