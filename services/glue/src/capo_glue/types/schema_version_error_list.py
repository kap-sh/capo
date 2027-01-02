"""Generated from Smithy shape ``com.amazonaws.glue#SchemaVersionErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.schema_version_error_item

SchemaVersionErrorList: TypeAlias = list[
    "capo_glue.types.schema_version_error_item.SchemaVersionErrorItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SchemaVersionErrorList:
    import capo_glue.types.schema_version_error_item

    out: SchemaVersionErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.schema_version_error_item._deserialize_aws_json_1_1(item)
        )
    return out
