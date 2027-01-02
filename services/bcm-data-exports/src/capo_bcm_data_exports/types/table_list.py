"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#TableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.table

TableList: TypeAlias = list["capo_bcm_data_exports.types.table.Table"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableList:
    import capo_bcm_data_exports.types.table

    out: TableList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bcm_data_exports.types.table._deserialize_aws_json_1_1(item))
    return out
