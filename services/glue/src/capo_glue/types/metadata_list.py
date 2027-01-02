"""Generated from Smithy shape ``com.amazonaws.glue#MetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.metadata_key_value_pair

MetadataList: TypeAlias = list[
    "capo_glue.types.metadata_key_value_pair.MetadataKeyValuePair"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetadataList) -> list:
    import capo_glue.types.metadata_key_value_pair

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.metadata_key_value_pair._serialize_aws_json_1_1(item)
        )
    return out
