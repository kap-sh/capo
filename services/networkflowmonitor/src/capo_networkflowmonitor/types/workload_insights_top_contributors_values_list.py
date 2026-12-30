"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#WorkloadInsightsTopContributorsValuesList``."""

from typing import TypeAlias

WorkloadInsightsTopContributorsValuesList: TypeAlias = list["float"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> WorkloadInsightsTopContributorsValuesList:
    return [float(item) for item in data if item is not None]
