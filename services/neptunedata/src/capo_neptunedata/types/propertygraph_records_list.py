"""Generated from Smithy shape ``com.amazonaws.neptunedata#PropertygraphRecordsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.propertygraph_record

PropertygraphRecordsList: TypeAlias = list[
    "capo_neptunedata.types.propertygraph_record.PropertygraphRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PropertygraphRecordsList:
    import capo_neptunedata.types.propertygraph_record

    out: PropertygraphRecordsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.propertygraph_record._deserialize_json(item))
    return out
