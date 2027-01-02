"""Generated from Smithy shape ``com.amazonaws.xray#ServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.service

ServiceList: TypeAlias = list["capo_xray.types.service.Service"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceList:
    import capo_xray.types.service

    out: ServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.service._deserialize_json(item))
    return out
