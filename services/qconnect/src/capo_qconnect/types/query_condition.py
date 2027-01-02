"""Generated from Smithy shape ``com.amazonaws.qconnect#QueryCondition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.query_condition_item


class QueryConditionSingleMember(TypedDict, closed=True):
    single: "capo_qconnect.types.query_condition_item.QueryConditionItem"


QueryCondition: TypeAlias = QueryConditionSingleMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: QueryCondition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"QueryCondition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "single" in value:
        import capo_qconnect.types.query_condition_item

        return {
            "single": capo_qconnect.types.query_condition_item._serialize_json(
                value["single"]
            )
        }
    else:
        raise SerializationError("QueryCondition: no variant present")
