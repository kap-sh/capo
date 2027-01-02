"""Generated from Smithy shape ``com.amazonaws.rdsdata#ColumnMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.boolean
    import capo_rds_data.types.integer
    import capo_rds_data.types.string


class ColumnMetadata(TypedDict, closed=True):
    name: NotRequired["capo_rds_data.types.string.String"]
    """<p>The name of the column.</p>"""
    type: "capo_rds_data.types.integer.Integer"
    """<p>The type of the column.</p>"""
    type_name: NotRequired["capo_rds_data.types.string.String"]
    """<p>The database-specific data type of the column.</p>"""
    label: NotRequired["capo_rds_data.types.string.String"]
    """<p>The label for the column.</p>"""
    schema_name: NotRequired["capo_rds_data.types.string.String"]
    """<p>The name of the schema that owns the table that includes the column.</p>"""
    table_name: NotRequired["capo_rds_data.types.string.String"]
    """<p>The name of the table that includes the column.</p>"""
    is_auto_increment: "capo_rds_data.types.boolean.Boolean"
    """<p>A value that indicates whether the column increments automatically.</p>"""
    is_signed: "capo_rds_data.types.boolean.Boolean"
    """<p>A value that indicates whether an integer column is signed.</p>"""
    is_currency: "capo_rds_data.types.boolean.Boolean"
    """<p>A value that indicates whether the column contains currency values.</p>"""
    is_case_sensitive: "capo_rds_data.types.boolean.Boolean"
    """<p>A value that indicates whether the column is case-sensitive.</p>"""
    nullable: "capo_rds_data.types.integer.Integer"
    """<p>A value that indicates whether the column is nullable.</p>"""
    precision: "capo_rds_data.types.integer.Integer"
    """<p>The precision value of a decimal number column.</p>"""
    scale: "capo_rds_data.types.integer.Integer"
    """<p>The scale value of a decimal number column.</p>"""
    array_base_column_type: "capo_rds_data.types.integer.Integer"
    """<p>The type of the column.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ColumnMetadata:
    out: ColumnMetadata = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    else:
        out["type"] = 0
    if data.get("typeName") is not None:
        out["type_name"] = data["typeName"]
    if data.get("label") is not None:
        out["label"] = data["label"]
    if data.get("schemaName") is not None:
        out["schema_name"] = data["schemaName"]
    if data.get("tableName") is not None:
        out["table_name"] = data["tableName"]
    if data.get("isAutoIncrement") is not None:
        out["is_auto_increment"] = data["isAutoIncrement"]
    else:
        out["is_auto_increment"] = False
    if data.get("isSigned") is not None:
        out["is_signed"] = data["isSigned"]
    else:
        out["is_signed"] = False
    if data.get("isCurrency") is not None:
        out["is_currency"] = data["isCurrency"]
    else:
        out["is_currency"] = False
    if data.get("isCaseSensitive") is not None:
        out["is_case_sensitive"] = data["isCaseSensitive"]
    else:
        out["is_case_sensitive"] = False
    if data.get("nullable") is not None:
        out["nullable"] = data["nullable"]
    else:
        out["nullable"] = 0
    if data.get("precision") is not None:
        out["precision"] = data["precision"]
    else:
        out["precision"] = 0
    if data.get("scale") is not None:
        out["scale"] = data["scale"]
    else:
        out["scale"] = 0
    if data.get("arrayBaseColumnType") is not None:
        out["array_base_column_type"] = data["arrayBaseColumnType"]
    else:
        out["array_base_column_type"] = 0
    return out
