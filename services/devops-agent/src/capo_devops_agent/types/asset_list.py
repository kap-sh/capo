"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.asset

AssetList: TypeAlias = list["capo_devops_agent.types.asset.Asset"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetList:
    import capo_devops_agent.types.asset

    out: AssetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.asset._deserialize_json(item))
    return out
