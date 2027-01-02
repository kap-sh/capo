"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.field_summary

FieldSummaryList: TypeAlias = list["capo_connectcases.types.field_summary.FieldSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FieldSummaryList:
    import capo_connectcases.types.field_summary

    out: FieldSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.field_summary._deserialize_json(item))
    return out
