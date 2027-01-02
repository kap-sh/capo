"""Generated from Smithy shape ``com.amazonaws.finspacedata#SchemaDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.column_list
    import capo_finspace_data.types.column_name_list


class SchemaDefinition(TypedDict, closed=True):
    columns: NotRequired["capo_finspace_data.types.column_list.ColumnList"]
    """<p>List of column definitions.</p>"""
    primary_key_columns: NotRequired[
        "capo_finspace_data.types.column_name_list.ColumnNameList"
    ]
    """<p>List of column names used for primary key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SchemaDefinition) -> dict:
    out: dict = {}
    if "columns" in value:
        import capo_finspace_data.types.column_list

        out["columns"] = capo_finspace_data.types.column_list._serialize_json(
            value["columns"]
        )
    if "primary_key_columns" in value:
        import capo_finspace_data.types.column_name_list

        out["primaryKeyColumns"] = (
            capo_finspace_data.types.column_name_list._serialize_json(
                value["primary_key_columns"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SchemaDefinition:
    out: SchemaDefinition = {}  # type: ignore[typeddict-item]
    if data.get("columns") is not None:
        import capo_finspace_data.types.column_list

        out["columns"] = capo_finspace_data.types.column_list._deserialize_json(
            data["columns"]
        )
    if data.get("primaryKeyColumns") is not None:
        import capo_finspace_data.types.column_name_list

        out["primary_key_columns"] = (
            capo_finspace_data.types.column_name_list._deserialize_json(
                data["primaryKeyColumns"]
            )
        )
    return out
