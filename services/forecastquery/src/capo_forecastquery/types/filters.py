"""Generated from Smithy shape ``com.amazonaws.forecastquery#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecastquery.types.attribute_name
    import capo_forecastquery.types.attribute_value

Filters: TypeAlias = dict[
    "capo_forecastquery.types.attribute_name.AttributeName",
    "capo_forecastquery.types.attribute_value.AttributeValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: Filters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
