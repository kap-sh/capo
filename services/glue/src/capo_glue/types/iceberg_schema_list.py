"""Generated from Smithy shape ``com.amazonaws.glue#IcebergSchemaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.iceberg_schema

IcebergSchemaList: TypeAlias = list["capo_glue.types.iceberg_schema.IcebergSchema"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IcebergSchemaList:
    import capo_glue.types.iceberg_schema

    out: IcebergSchemaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.iceberg_schema._deserialize_aws_json_1_1(item))
    return out
