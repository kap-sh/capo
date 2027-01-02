"""Generated from Smithy shape ``com.amazonaws.rdsdata#ResultSetMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.long
    import capo_rds_data.types.metadata


class ResultSetMetadata(TypedDict, closed=True):
    column_count: "capo_rds_data.types.long.Long"
    """<p>The number of columns in the result set.</p>"""
    column_metadata: NotRequired["capo_rds_data.types.metadata.Metadata"]
    """<p>The metadata of the columns in the result set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResultSetMetadata:
    out: ResultSetMetadata = {}  # type: ignore[typeddict-item]
    if data.get("columnCount") is not None:
        out["column_count"] = data["columnCount"]
    else:
        out["column_count"] = 0
    if data.get("columnMetadata") is not None:
        import capo_rds_data.types.metadata

        out["column_metadata"] = capo_rds_data.types.metadata._deserialize_json(
            data["columnMetadata"]
        )
    return out
