"""Generated from Smithy shape ``com.amazonaws.glue#GlueSchemas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.glue_schema

GlueSchemas: TypeAlias = list["capo_glue.types.glue_schema.GlueSchema"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlueSchemas) -> list:
    import capo_glue.types.glue_schema

    out: list = []
    for item in value:
        out.append(capo_glue.types.glue_schema._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> GlueSchemas:
    import capo_glue.types.glue_schema

    out: GlueSchemas = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.glue_schema._deserialize_aws_json_1_1(item))
    return out
