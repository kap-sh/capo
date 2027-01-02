"""Generated from Smithy shape ``com.amazonaws.emrcontainers#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.string256

SubnetIds: TypeAlias = list["capo_emr_containers.types.string256.String256"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubnetIds:
    return [item for item in data if item is not None]
