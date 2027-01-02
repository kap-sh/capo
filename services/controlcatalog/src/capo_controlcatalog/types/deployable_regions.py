"""Generated from Smithy shape ``com.amazonaws.controlcatalog#DeployableRegions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.region_code

DeployableRegions: TypeAlias = list["capo_controlcatalog.types.region_code.RegionCode"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeployableRegions:
    return [item for item in data if item is not None]
