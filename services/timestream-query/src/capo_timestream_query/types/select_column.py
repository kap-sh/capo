"""Generated from Smithy shape ``com.amazonaws.timestreamquery#SelectColumn``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.nullable_boolean
    import capo_timestream_query.types.resource_name
    import capo_timestream_query.types.string
    import capo_timestream_query.types.type


class SelectColumn(TypedDict, closed=True):
    name: NotRequired["capo_timestream_query.types.string.String"]
    """<p>Name of the column.</p>"""
    type: NotRequired["capo_timestream_query.types.type.Type"]
    database_name: NotRequired["capo_timestream_query.types.resource_name.ResourceName"]
    """<p> Database that has this column.</p>"""
    table_name: NotRequired["capo_timestream_query.types.resource_name.ResourceName"]
    """<p>Table within the database that has this column. </p>"""
    aliased: NotRequired["capo_timestream_query.types.nullable_boolean.NullableBoolean"]
    """<p>True, if the column name was aliased by the query. False otherwise.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SelectColumn:
    out: SelectColumn = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_timestream_query.types.type

        out["type"] = capo_timestream_query.types.type._deserialize_aws_json_1_0(
            data["Type"]
        )
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("Aliased") is not None:
        out["aliased"] = data["Aliased"]
    return out
