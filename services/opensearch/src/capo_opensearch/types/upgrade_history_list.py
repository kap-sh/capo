"""Generated from Smithy shape ``com.amazonaws.opensearch#UpgradeHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.upgrade_history

UpgradeHistoryList: TypeAlias = list[
    "capo_opensearch.types.upgrade_history.UpgradeHistory"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpgradeHistoryList:
    import capo_opensearch.types.upgrade_history

    out: UpgradeHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.upgrade_history._deserialize_json(item))
    return out
