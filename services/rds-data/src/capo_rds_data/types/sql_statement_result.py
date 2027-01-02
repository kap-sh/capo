"""Generated from Smithy shape ``com.amazonaws.rdsdata#SqlStatementResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.records_updated
    import capo_rds_data.types.result_frame


class SqlStatementResult(TypedDict, closed=True):
    result_frame: NotRequired["capo_rds_data.types.result_frame.ResultFrame"]
    """<p>The result set of the SQL statement.</p>"""
    number_of_records_updated: "capo_rds_data.types.records_updated.RecordsUpdated"
    """<p>The number of records updated by a SQL statement.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SqlStatementResult:
    out: SqlStatementResult = {}  # type: ignore[typeddict-item]
    if data.get("resultFrame") is not None:
        import capo_rds_data.types.result_frame

        out["result_frame"] = capo_rds_data.types.result_frame._deserialize_json(
            data["resultFrame"]
        )
    if data.get("numberOfRecordsUpdated") is not None:
        out["number_of_records_updated"] = data["numberOfRecordsUpdated"]
    else:
        out["number_of_records_updated"] = 0
    return out
