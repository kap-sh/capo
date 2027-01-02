"""Generated from Smithy shape ``com.amazonaws.supplychain#DataIntegrationEventType``."""

from typing import Literal, TypeAlias, cast

DataIntegrationEventType: TypeAlias = Literal[
    "scn.data.forecast",
    "scn.data.inventorylevel",
    "scn.data.inboundorder",
    "scn.data.inboundorderline",
    "scn.data.inboundorderlineschedule",
    "scn.data.outboundorderline",
    "scn.data.outboundshipment",
    "scn.data.processheader",
    "scn.data.processoperation",
    "scn.data.processproduct",
    "scn.data.reservation",
    "scn.data.shipment",
    "scn.data.shipmentstop",
    "scn.data.shipmentstoporder",
    "scn.data.supplyplan",
    "scn.data.dataset",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataIntegrationEventType) -> str:
    return value


def _deserialize_json(data: str) -> DataIntegrationEventType:
    return cast(DataIntegrationEventType, data)
