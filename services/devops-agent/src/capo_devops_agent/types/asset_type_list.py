"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssetTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.asset_type_summary

AssetTypeList: TypeAlias = list[
    "capo_devops_agent.types.asset_type_summary.AssetTypeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetTypeList:
    import capo_devops_agent.types.asset_type_summary

    out: AssetTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.asset_type_summary._deserialize_json(item))
    return out
