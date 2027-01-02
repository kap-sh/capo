"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GatewayIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.gateway_id

GatewayIdList: TypeAlias = list["capo_rtbfabric.types.gateway_id.GatewayId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GatewayIdList:
    return [item for item in data if item is not None]
