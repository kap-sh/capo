"""Generated from Smithy shape ``com.amazonaws.glue#ConfigurationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.configuration_object
    import capo_glue.types.name_string

ConfigurationMap: TypeAlias = dict[
    "capo_glue.types.name_string.NameString",
    "capo_glue.types.configuration_object.ConfigurationObject",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ConfigurationMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_glue.types.configuration_object

        out[key] = capo_glue.types.configuration_object._serialize_aws_json_1_1(value)
    return out


def _deserialize_aws_json_1_1(data: dict) -> ConfigurationMap:
    out: ConfigurationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_glue.types.configuration_object

        out[key] = capo_glue.types.configuration_object._deserialize_aws_json_1_1(value)
    return out
