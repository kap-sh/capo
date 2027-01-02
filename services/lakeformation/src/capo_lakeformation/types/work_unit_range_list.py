"""Generated from Smithy shape ``com.amazonaws.lakeformation#WorkUnitRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.work_unit_range

WorkUnitRangeList: TypeAlias = list[
    "capo_lakeformation.types.work_unit_range.WorkUnitRange"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkUnitRangeList:
    import capo_lakeformation.types.work_unit_range

    out: WorkUnitRangeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.work_unit_range._deserialize_json(item))
    return out
