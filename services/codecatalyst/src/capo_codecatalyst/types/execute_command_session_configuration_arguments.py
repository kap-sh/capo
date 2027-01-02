"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ExecuteCommandSessionConfigurationArguments``."""

from typing import TypeAlias

ExecuteCommandSessionConfigurationArguments: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ExecuteCommandSessionConfigurationArguments) -> list:
    return list(value)
