"""Generated from Smithy shape ``com.amazonaws.devopsagent#NewRelicAlertPolicyIds``."""

from typing import TypeAlias

NewRelicAlertPolicyIds: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: NewRelicAlertPolicyIds) -> list:
    return list(value)
