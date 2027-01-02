"""Generated from Smithy shape ``com.amazonaws.glue#IcebergSortOrderFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.iceberg_sort_field

IcebergSortOrderFieldList: TypeAlias = list[
    "capo_glue.types.iceberg_sort_field.IcebergSortField"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IcebergSortOrderFieldList) -> list:
    import capo_glue.types.iceberg_sort_field

    out: list = []
    for item in value:
        out.append(capo_glue.types.iceberg_sort_field._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> IcebergSortOrderFieldList:
    import capo_glue.types.iceberg_sort_field

    out: IcebergSortOrderFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.iceberg_sort_field._deserialize_aws_json_1_1(item))
    return out
