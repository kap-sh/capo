"""Generated from Smithy shape ``com.amazonaws.devopsagent#NewRelicApplicationIds``."""

from typing import TypeAlias

NewRelicApplicationIds: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: NewRelicApplicationIds) -> list:
    return list(value)
