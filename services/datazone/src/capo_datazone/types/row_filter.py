"""Generated from Smithy shape ``com.amazonaws.datazone#RowFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError, SerializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.row_filter_expression
    import capo_datazone.types.row_filter_list


class RowFilterExpressionMember(TypedDict, closed=True):
    expression: "capo_datazone.types.row_filter_expression.RowFilterExpression"


RowFilterAndMember = TypedDict(
    "RowFilterAndMember",
    {
        "and": "capo_datazone.types.row_filter_list.RowFilterList",
    },
    closed=True,
)
RowFilterOrMember = TypedDict(
    "RowFilterOrMember",
    {
        "or": "capo_datazone.types.row_filter_list.RowFilterList",
    },
    closed=True,
)

RowFilter: TypeAlias = (
    RowFilterExpressionMember
    | RowFilterAndMember
    | RowFilterOrMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RowFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RowFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "expression" in value:
        import capo_datazone.types.row_filter_expression

        return {
            "expression": capo_datazone.types.row_filter_expression._serialize_json(
                value["expression"]
            )
        }
    elif "and" in value:
        import capo_datazone.types.row_filter_list

        return {
            "and": capo_datazone.types.row_filter_list._serialize_json(value["and"])
        }
    elif "or" in value:
        import capo_datazone.types.row_filter_list

        return {"or": capo_datazone.types.row_filter_list._serialize_json(value["or"])}
    else:
        raise SerializationError("RowFilter: no variant present")


def _deserialize_json(data: dict) -> RowFilter:
    if data.get("expression") is not None:
        import capo_datazone.types.row_filter_expression

        return {
            "expression": capo_datazone.types.row_filter_expression._deserialize_json(
                data["expression"]
            )
        }
    elif data.get("and") is not None:
        import capo_datazone.types.row_filter_list

        return {
            "and": capo_datazone.types.row_filter_list._deserialize_json(data["and"])
        }
    elif data.get("or") is not None:
        import capo_datazone.types.row_filter_list

        return {"or": capo_datazone.types.row_filter_list._deserialize_json(data["or"])}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RowFilter: no recognized variant key")
