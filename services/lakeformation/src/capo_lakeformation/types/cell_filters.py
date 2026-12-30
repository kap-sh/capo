"""Generated from Smithy shape ``com.amazonaws.lakeformation#CellFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.cell_filter

CellFilters: TypeAlias = list["capo_lakeformation.types.cell_filter.CellFilter"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CellFilters:
    import capo_lakeformation.types.cell_filter

    out: CellFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.cell_filter.deserialize_json(item))
    return out
