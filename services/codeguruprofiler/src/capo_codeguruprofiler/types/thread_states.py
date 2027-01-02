"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#ThreadStates``."""

from typing import TypeAlias

ThreadStates: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ThreadStates) -> list:
    return list(value)


def _deserialize_json(data: list) -> ThreadStates:
    return [item for item in data if item is not None]
