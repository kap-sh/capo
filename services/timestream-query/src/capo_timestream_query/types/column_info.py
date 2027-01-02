"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ColumnInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_timestream_query.errors import DeserializationError

if TYPE_CHECKING:
    import capo_timestream_query.types.string
    import capo_timestream_query.types.type


class ColumnInfo(TypedDict, closed=True):
    name: NotRequired["capo_timestream_query.types.string.String"]
    """<p> The name of the result set column. The name of the result set is available for columns of all data types except for arrays. </p>"""
    type: "capo_timestream_query.types.type.Type"
    """<p>The data type of the result set column. The data type can be a scalar or complex. Scalar data types are integers, strings, doubles, Booleans, and others. Complex data types are types such as arrays, rows, and others. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ColumnInfo:
    out: ColumnInfo = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_timestream_query.types.type

        out["type"] = capo_timestream_query.types.type._deserialize_aws_json_1_0(
            data["Type"]
        )
    else:
        raise DeserializationError("ColumnInfo.type required")
    return out
