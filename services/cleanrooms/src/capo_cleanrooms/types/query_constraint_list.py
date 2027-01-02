"""Generated from Smithy shape ``com.amazonaws.cleanrooms#QueryConstraintList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.query_constraint

QueryConstraintList: TypeAlias = list[
    "capo_cleanrooms.types.query_constraint.QueryConstraint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryConstraintList:
    import capo_cleanrooms.types.query_constraint

    out: QueryConstraintList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.query_constraint._deserialize_json(item))
    return out
