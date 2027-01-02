"""Generated from Smithy shape ``com.amazonaws.qconnect#QueryConditionExpression``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.query_condition

QueryConditionExpression: TypeAlias = list[
    "capo_qconnect.types.query_condition.QueryCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryConditionExpression) -> list:
    import capo_qconnect.types.query_condition

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.query_condition._serialize_json(item))
    return out
