"""Generated from Smithy shape ``com.amazonaws.devopsagent#PagerDutyScopes``."""

from typing import TypeAlias

PagerDutyScopes: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: PagerDutyScopes) -> list:
    return list(value)
