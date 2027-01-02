"""Generated from Smithy shape ``com.amazonaws.securityhub#FindingHistoryUpdatesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.finding_history_update

FindingHistoryUpdatesList: TypeAlias = list[
    "capo_securityhub.types.finding_history_update.FindingHistoryUpdate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingHistoryUpdatesList:
    import capo_securityhub.types.finding_history_update

    out: FindingHistoryUpdatesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.finding_history_update._deserialize_json(item)
        )
    return out
