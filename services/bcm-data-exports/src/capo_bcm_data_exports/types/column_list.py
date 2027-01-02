"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.column

ColumnList: TypeAlias = list["capo_bcm_data_exports.types.column.Column"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ColumnList:
    import capo_bcm_data_exports.types.column

    out: ColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bcm_data_exports.types.column._deserialize_aws_json_1_1(item))
    return out
