"""Generated from Smithy shape ``com.amazonaws.neptunedata#SparqlRecordsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.sparql_record

SparqlRecordsList: TypeAlias = list["capo_neptunedata.types.sparql_record.SparqlRecord"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SparqlRecordsList:
    import capo_neptunedata.types.sparql_record

    out: SparqlRecordsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.sparql_record._deserialize_json(item))
    return out
