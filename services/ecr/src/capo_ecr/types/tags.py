"""Generated from Smithy shape ``com.amazonaws.ecr#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.tag_key
    import capo_ecr.types.tag_value

Tags: TypeAlias = dict[
    "capo_ecr.types.tag_key.TagKey", "capo_ecr.types.tag_value.TagValue"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Tags:
    out: Tags = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
