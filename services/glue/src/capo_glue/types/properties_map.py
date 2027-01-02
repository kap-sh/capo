"""Generated from Smithy shape ``com.amazonaws.glue#PropertiesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.property
    import capo_glue.types.property_name

PropertiesMap: TypeAlias = dict[
    "capo_glue.types.property_name.PropertyName", "capo_glue.types.property.Property"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PropertiesMap:
    out: PropertiesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_glue.types.property

        out[key] = capo_glue.types.property._deserialize_aws_json_1_1(value)
    return out
