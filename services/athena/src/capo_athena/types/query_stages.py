"""Generated from Smithy shape ``com.amazonaws.athena#QueryStages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.query_stage

QueryStages: TypeAlias = list["capo_athena.types.query_stage.QueryStage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryStages:
    import capo_athena.types.query_stage

    out: QueryStages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.query_stage._deserialize_json(item))
    return out
