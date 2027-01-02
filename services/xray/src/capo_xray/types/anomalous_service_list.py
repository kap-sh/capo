"""Generated from Smithy shape ``com.amazonaws.xray#AnomalousServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.anomalous_service

AnomalousServiceList: TypeAlias = list[
    "capo_xray.types.anomalous_service.AnomalousService"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnomalousServiceList:
    import capo_xray.types.anomalous_service

    out: AnomalousServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.anomalous_service._deserialize_json(item))
    return out
