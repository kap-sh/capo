"""Generated from Smithy shape ``com.amazonaws.lakeformation#TableObjectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.table_object

TableObjectList: TypeAlias = list["capo_lakeformation.types.table_object.TableObject"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TableObjectList:
    import capo_lakeformation.types.table_object

    out: TableObjectList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.table_object._deserialize_json(item))
    return out
