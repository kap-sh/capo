"""Generated from Smithy shape ``com.amazonaws.athena#ResultSetMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.column_info_list


class ResultSetMetadata(TypedDict, closed=True):
    column_info: NotRequired["capo_athena.types.column_info_list.ColumnInfoList"]
    """<p>Information about the columns returned in a query result metadata.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ResultSetMetadata) -> dict:
    out: dict = {}
    if "column_info" in value:
        import capo_athena.types.column_info_list

        out["ColumnInfo"] = capo_athena.types.column_info_list.serialize_json(
            value["column_info"]
        )
    return out


def deserialize_json(data: dict) -> ResultSetMetadata:
    out: ResultSetMetadata = {}  # type: ignore[typeddict-item]
    if data.get("ColumnInfo") is not None:
        import capo_athena.types.column_info_list

        out["column_info"] = capo_athena.types.column_info_list.deserialize_json(
            data["ColumnInfo"]
        )
    return out
