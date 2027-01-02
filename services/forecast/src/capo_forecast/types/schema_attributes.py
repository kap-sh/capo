"""Generated from Smithy shape ``com.amazonaws.forecast#SchemaAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.schema_attribute

SchemaAttributes: TypeAlias = list[
    "capo_forecast.types.schema_attribute.SchemaAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SchemaAttributes) -> list:
    import capo_forecast.types.schema_attribute

    out: list = []
    for item in value:
        out.append(capo_forecast.types.schema_attribute._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SchemaAttributes:
    import capo_forecast.types.schema_attribute

    out: SchemaAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecast.types.schema_attribute._deserialize_aws_json_1_1(item))
    return out
