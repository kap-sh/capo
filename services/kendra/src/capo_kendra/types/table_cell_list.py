"""Generated from Smithy shape ``com.amazonaws.kendra#TableCellList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.table_cell

TableCellList: TypeAlias = list["capo_kendra.types.table_cell.TableCell"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableCellList:
    import capo_kendra.types.table_cell

    out: TableCellList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.table_cell._deserialize_aws_json_1_1(item))
    return out
