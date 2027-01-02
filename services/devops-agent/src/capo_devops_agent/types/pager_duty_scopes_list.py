"""Generated from Smithy shape ``com.amazonaws.devopsagent#PagerDutyScopesList``."""

from typing import TypeAlias

PagerDutyScopesList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PagerDutyScopesList:
    return [item for item in data if item is not None]
