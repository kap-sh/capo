"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DatumList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.datum

DatumList: TypeAlias = list["capo_iotsitewise.types.datum.Datum"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatumList:
    import capo_iotsitewise.types.datum

    out: DatumList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.datum._deserialize_json(item))
    return out
