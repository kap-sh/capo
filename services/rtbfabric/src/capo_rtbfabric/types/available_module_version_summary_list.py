"""Generated from Smithy shape ``com.amazonaws.rtbfabric#AvailableModuleVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.available_module_version_summary

AvailableModuleVersionSummaryList: TypeAlias = list[
    "capo_rtbfabric.types.available_module_version_summary.AvailableModuleVersionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: AvailableModuleVersionSummaryList) -> list:
    import capo_rtbfabric.types.available_module_version_summary

    out: list = []
    for item in value:
        out.append(
            capo_rtbfabric.types.available_module_version_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> AvailableModuleVersionSummaryList:
    import capo_rtbfabric.types.available_module_version_summary

    out: AvailableModuleVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rtbfabric.types.available_module_version_summary.deserialize_json(item)
        )
    return out
