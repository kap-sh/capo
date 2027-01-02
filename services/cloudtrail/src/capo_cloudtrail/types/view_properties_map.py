"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ViewPropertiesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.view_properties_key
    import capo_cloudtrail.types.view_properties_value

ViewPropertiesMap: TypeAlias = dict[
    "capo_cloudtrail.types.view_properties_key.ViewPropertiesKey",
    "capo_cloudtrail.types.view_properties_value.ViewPropertiesValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ViewPropertiesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> ViewPropertiesMap:
    out: ViewPropertiesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
