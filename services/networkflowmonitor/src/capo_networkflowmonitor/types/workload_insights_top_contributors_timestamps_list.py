"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#WorkloadInsightsTopContributorsTimestampsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import datetime

WorkloadInsightsTopContributorsTimestampsList: TypeAlias = list["datetime.datetime"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkloadInsightsTopContributorsTimestampsList:
    import capo_networkflowmonitor.types._prelude.timestamp

    out: WorkloadInsightsTopContributorsTimestampsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkflowmonitor.types._prelude.timestamp._deserialize_json(item)
        )
    return out
