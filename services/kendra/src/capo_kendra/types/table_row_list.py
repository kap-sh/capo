"""Generated from Smithy shape ``com.amazonaws.kendra#TableRowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.table_row

TableRowList: TypeAlias = list["capo_kendra.types.table_row.TableRow"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableRowList:
    import capo_kendra.types.table_row

    out: TableRowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.table_row._deserialize_aws_json_1_1(item))
    return out
