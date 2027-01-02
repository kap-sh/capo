"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#Records``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.record

Records: TypeAlias = list["capo_observabilityadmin.types.record.Record"]


# --- restJson1 ser/de ---
def _serialize_json(value: Records) -> list:
    import capo_observabilityadmin.types.record

    out: list = []
    for item in value:
        out.append(capo_observabilityadmin.types.record._serialize_json(item))
    return out
