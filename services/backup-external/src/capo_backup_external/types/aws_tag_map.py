"""Generated from Smithy shape ``com.amazonaws.backupexternal#AwsTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.tag_key
    import capo_backup_external.types.tag_value

AwsTagMap: TypeAlias = dict[
    "capo_backup_external.types.tag_key.TagKey",
    "capo_backup_external.types.tag_value.TagValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: AwsTagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> AwsTagMap:
    out: AwsTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
