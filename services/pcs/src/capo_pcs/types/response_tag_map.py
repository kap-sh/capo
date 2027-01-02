"""Generated from Smithy shape ``com.amazonaws.pcs#ResponseTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.tag_key
    import capo_pcs.types.tag_value

ResponseTagMap: TypeAlias = dict[
    "capo_pcs.types.tag_key.TagKey", "capo_pcs.types.tag_value.TagValue"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ResponseTagMap:
    out: ResponseTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
