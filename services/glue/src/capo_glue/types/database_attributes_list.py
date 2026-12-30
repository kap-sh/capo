"""Generated from Smithy shape ``com.amazonaws.glue#DatabaseAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.database_attributes

DatabaseAttributesList: TypeAlias = list[
    "capo_glue.types.database_attributes.DatabaseAttributes"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DatabaseAttributesList) -> list:
    import capo_glue.types.database_attributes

    out: list = []
    for item in value:
        out.append(capo_glue.types.database_attributes.serialize_aws_json_1_1(item))
    return out
