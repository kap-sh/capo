"""Generated from Smithy shape ``com.amazonaws.iotsitewise#PortalTools``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.name

PortalTools: TypeAlias = list["capo_iotsitewise.types.name.Name"]


# --- restJson1 ser/de ---
def _serialize_json(value: PortalTools) -> list:
    return list(value)


def _deserialize_json(data: list) -> PortalTools:
    return [item for item in data if item is not None]
