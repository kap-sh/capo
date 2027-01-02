"""Generated from Smithy shape ``com.amazonaws.rum#Telemetries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.telemetry

Telemetries: TypeAlias = list["capo_rum.types.telemetry.Telemetry"]


# --- restJson1 ser/de ---
def _serialize_json(value: Telemetries) -> list:
    return list(value)


def _deserialize_json(data: list) -> Telemetries:
    return [item for item in data if item is not None]
