"""Generated from Smithy shape ``com.amazonaws.panorama#DnsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.dns

DnsList: TypeAlias = list["capo_panorama.types.dns.Dns"]


# --- restJson1 ser/de ---
def _serialize_json(value: DnsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> DnsList:
    return [item for item in data if item is not None]
