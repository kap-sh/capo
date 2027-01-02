"""Generated from Smithy shape ``com.amazonaws.coda#RoleTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.tag_key
    import capo_coda.types.tag_value

RoleTagMap: TypeAlias = dict[
    "capo_coda.types.tag_key.TagKey", "capo_coda.types.tag_value.TagValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: RoleTagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_0(data: dict) -> RoleTagMap:
    out: RoleTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
