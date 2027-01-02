"""Generated from Smithy shape ``com.amazonaws.grafana#VpceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.vpce_id

VpceIds: TypeAlias = list["capo_grafana.types.vpce_id.VpceId"]


# --- restJson1 ser/de ---
def _serialize_json(value: VpceIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> VpceIds:
    return [item for item in data if item is not None]
