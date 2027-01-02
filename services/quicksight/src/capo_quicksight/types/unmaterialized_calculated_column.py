"""Generated from Smithy shape ``com.amazonaws.quicksight#UnmaterializedCalculatedColumn``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.column_data_sub_type
    import capo_quicksight.types.column_data_type
    import capo_quicksight.types.column_id
    import capo_quicksight.types.column_name
    import capo_quicksight.types.data_set_calculated_field_expression


class UnmaterializedCalculatedColumn(TypedDict, closed=True):
    column_id: "capo_quicksight.types.column_id.ColumnId"
    """<p>A unique ID to identify the unmaterialized calculated column.</p>"""
    column_name: "capo_quicksight.types.column_name.ColumnName"
    """<p>The name of the unmaterialized calculated column.</p>"""
    expression: "capo_quicksight.types.data_set_calculated_field_expression.DataSetCalculatedFieldExpression"
    """<p>An expression that defines the unmaterialized calculated column.</p>"""
    type: NotRequired["capo_quicksight.types.column_data_type.ColumnDataType"]
    """<p>The data type of the unmaterialized calculated column.</p>"""
    sub_type: NotRequired[
        "capo_quicksight.types.column_data_sub_type.ColumnDataSubType"
    ]
    """<p>The sub data type of the unmaterialized calculated column.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UnmaterializedCalculatedColumn) -> dict:
    out: dict = {}
    out["ColumnId"] = value["column_id"]
    out["ColumnName"] = value["column_name"]
    out["Expression"] = value["expression"]
    if "type" in value:
        import capo_quicksight.types.column_data_type

        out["Type"] = capo_quicksight.types.column_data_type._serialize_json(
            value["type"]
        )
    if "sub_type" in value:
        import capo_quicksight.types.column_data_sub_type

        out["SubType"] = capo_quicksight.types.column_data_sub_type._serialize_json(
            value["sub_type"]
        )
    return out


def _deserialize_json(data: dict) -> UnmaterializedCalculatedColumn:
    out: UnmaterializedCalculatedColumn = {}  # type: ignore[typeddict-item]
    if data.get("ColumnId") is not None:
        out["column_id"] = data["ColumnId"]
    else:
        out["column_id"] = ""
    if data.get("ColumnName") is not None:
        out["column_name"] = data["ColumnName"]
    else:
        out["column_name"] = ""
    if data.get("Expression") is not None:
        out["expression"] = data["Expression"]
    else:
        out["expression"] = ""
    if data.get("Type") is not None:
        import capo_quicksight.types.column_data_type

        out["type"] = capo_quicksight.types.column_data_type._deserialize_json(
            data["Type"]
        )
    if data.get("SubType") is not None:
        import capo_quicksight.types.column_data_sub_type

        out["sub_type"] = capo_quicksight.types.column_data_sub_type._deserialize_json(
            data["SubType"]
        )
    return out


def _redact_sensitive(value: UnmaterializedCalculatedColumn) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "expression" in value:
        out["expression"] = "*** Sensitive Data Redacted ***"
    return out
