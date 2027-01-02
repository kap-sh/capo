"""Generated from Smithy shape ``com.amazonaws.glue#PublishDataQualityResultDescriptors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

PublishDataQualityResultDescriptors: TypeAlias = dict[
    "capo_glue.types.name_string.NameString", "capo_glue.types.name_string.NameString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    input_to_serialize: PublishDataQualityResultDescriptors,
) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> PublishDataQualityResultDescriptors:
    out: PublishDataQualityResultDescriptors = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
