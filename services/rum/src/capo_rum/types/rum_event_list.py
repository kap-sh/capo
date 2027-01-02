"""Generated from Smithy shape ``com.amazonaws.rum#RumEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.rum_event

RumEventList: TypeAlias = list["capo_rum.types.rum_event.RumEvent"]


# --- restJson1 ser/de ---
def _serialize_json(value: RumEventList) -> list:
    import capo_rum.types.rum_event

    out: list = []
    for item in value:
        out.append(capo_rum.types.rum_event._serialize_json(item))
    return out
