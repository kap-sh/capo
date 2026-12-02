"""Generated from Smithy shape ``com.amazonaws.backupexternal#PutAgentUpgradeSettingsOutput``."""

from typing_extensions import TypedDict


class PutAgentUpgradeSettingsOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: PutAgentUpgradeSettingsOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> PutAgentUpgradeSettingsOutput:
    out: PutAgentUpgradeSettingsOutput = {}  # type: ignore[typeddict-item]
    return out
