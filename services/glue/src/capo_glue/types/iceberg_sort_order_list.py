"""Generated from Smithy shape ``com.amazonaws.glue#IcebergSortOrderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.iceberg_sort_order

IcebergSortOrderList: TypeAlias = list[
    "capo_glue.types.iceberg_sort_order.IcebergSortOrder"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IcebergSortOrderList:
    import capo_glue.types.iceberg_sort_order

    out: IcebergSortOrderList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.iceberg_sort_order._deserialize_aws_json_1_1(item))
    return out
