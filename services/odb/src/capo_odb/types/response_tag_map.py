"""Generated from Smithy shape ``com.amazonaws.odb#ResponseTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.tag_key
    import capo_odb.types.tag_value

ResponseTagMap: TypeAlias = dict[
    "capo_odb.types.tag_key.TagKey", "capo_odb.types.tag_value.TagValue"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ResponseTagMap:
    out: ResponseTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
