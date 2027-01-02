"""Generated from Smithy shape ``com.amazonaws.athena#QueryStagePlanNodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.query_stage_plan_node

QueryStagePlanNodes: TypeAlias = list[
    "capo_athena.types.query_stage_plan_node.QueryStagePlanNode"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryStagePlanNodes:
    import capo_athena.types.query_stage_plan_node

    out: QueryStagePlanNodes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.query_stage_plan_node._deserialize_json(item))
    return out
