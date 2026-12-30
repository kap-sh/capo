"""Generated from Smithy shape ``com.amazonaws.xray#ServiceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.service_id

ServiceIds: TypeAlias = list["capo_xray.types.service_id.ServiceId"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ServiceIds:
    import capo_xray.types.service_id

    out: ServiceIds = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.service_id.deserialize_json(item))
    return out
