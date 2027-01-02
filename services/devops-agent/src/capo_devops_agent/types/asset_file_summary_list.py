"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssetFileSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.asset_file_summary

AssetFileSummaryList: TypeAlias = list[
    "capo_devops_agent.types.asset_file_summary.AssetFileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetFileSummaryList:
    import capo_devops_agent.types.asset_file_summary

    out: AssetFileSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.asset_file_summary._deserialize_json(item))
    return out
