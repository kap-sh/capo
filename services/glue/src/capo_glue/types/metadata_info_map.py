"""Generated from Smithy shape ``com.amazonaws.glue#MetadataInfoMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.metadata_info
    import capo_glue.types.metadata_key_string

MetadataInfoMap: TypeAlias = dict[
    "capo_glue.types.metadata_key_string.MetadataKeyString",
    "capo_glue.types.metadata_info.MetadataInfo",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetadataInfoMap:
    out: MetadataInfoMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_glue.types.metadata_info

        out[key] = capo_glue.types.metadata_info._deserialize_aws_json_1_1(value)
    return out
