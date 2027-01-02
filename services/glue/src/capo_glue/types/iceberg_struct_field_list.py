"""Generated from Smithy shape ``com.amazonaws.glue#IcebergStructFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.iceberg_struct_field

IcebergStructFieldList: TypeAlias = list[
    "capo_glue.types.iceberg_struct_field.IcebergStructField"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IcebergStructFieldList) -> list:
    import capo_glue.types.iceberg_struct_field

    out: list = []
    for item in value:
        out.append(capo_glue.types.iceberg_struct_field._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> IcebergStructFieldList:
    import capo_glue.types.iceberg_struct_field

    out: IcebergStructFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.iceberg_struct_field._deserialize_aws_json_1_1(item))
    return out
