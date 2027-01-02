"""Generated from Smithy shape ``com.amazonaws.devopsagent#NewRelicEntityGuids``."""

from typing import TypeAlias

NewRelicEntityGuids: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: NewRelicEntityGuids) -> list:
    return list(value)
