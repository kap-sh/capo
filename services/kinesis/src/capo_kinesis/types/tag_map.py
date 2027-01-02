"""Generated from Smithy shape ``com.amazonaws.kinesis#TagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.tag_key
    import capo_kinesis.types.tag_value

TagMap: TypeAlias = dict[
    "capo_kinesis.types.tag_key.TagKey", "capo_kinesis.types.tag_value.TagValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: TagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
