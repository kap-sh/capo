"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ObjectiveSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.objective_summary

ObjectiveSummaryList: TypeAlias = list[
    "capo_controlcatalog.types.objective_summary.ObjectiveSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ObjectiveSummaryList:
    import capo_controlcatalog.types.objective_summary

    out: ObjectiveSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controlcatalog.types.objective_summary._deserialize_json(item))
    return out
