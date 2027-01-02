"""Generated from Smithy shape ``com.amazonaws.rtbfabric#AvailableModuleSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.available_module_summary

AvailableModuleSummaryList: TypeAlias = list[
    "capo_rtbfabric.types.available_module_summary.AvailableModuleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AvailableModuleSummaryList:
    import capo_rtbfabric.types.available_module_summary

    out: AvailableModuleSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rtbfabric.types.available_module_summary._deserialize_json(item)
        )
    return out
