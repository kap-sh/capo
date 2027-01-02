"""Generated from Smithy shape ``com.amazonaws.controlcatalog#CommonControlSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.common_control_summary

CommonControlSummaryList: TypeAlias = list[
    "capo_controlcatalog.types.common_control_summary.CommonControlSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CommonControlSummaryList:
    import capo_controlcatalog.types.common_control_summary

    out: CommonControlSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_controlcatalog.types.common_control_summary._deserialize_json(item)
        )
    return out
