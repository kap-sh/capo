"""Generated from Smithy shape ``com.amazonaws.athena#QueryStages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.query_stage

QueryStages: TypeAlias = list["capo_athena.types.query_stage.QueryStage"]


# --- restJson1 ser/de ---
def serialize_json(value: QueryStages) -> list:
    import capo_athena.types.query_stage

    out: list = []
    for item in value:
        out.append(capo_athena.types.query_stage.serialize_json(item))
    return out


def deserialize_json(data: list) -> QueryStages:
    import capo_athena.types.query_stage

    out: QueryStages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.query_stage.deserialize_json(item))
    return out
