"""Generated from Smithy shape ``com.amazonaws.datazone#LineageSqlQueryRunDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.failed_query_processing_error_messages


class LineageSqlQueryRunDetails(TypedDict, closed=True):
    query_start_time: NotRequired["datetime.datetime"]
    """<p>The query start time in the SQL query run details of a data lineage run.</p>"""
    query_end_time: NotRequired["datetime.datetime"]
    """<p>The query end time in the SQL query run details of a data lineage run.</p>"""
    total_queries_processed: NotRequired["int"]
    """<p>The total queries processed in the SQL query run details of a data lineage run.</p>"""
    num_queries_failed: NotRequired["int"]
    """<p>The number of queries that failed in the SQL query run details of a data lineage run.</p>"""
    error_messages: NotRequired[
        "capo_datazone.types.failed_query_processing_error_messages.FailedQueryProcessingErrorMessages"
    ]
    """<p>The error message of the SQL query run details of a data lineage run.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LineageSqlQueryRunDetails:
    out: LineageSqlQueryRunDetails = {}  # type: ignore[typeddict-item]
    if data.get("queryStartTime") is not None:
        import capo_datazone.types._prelude.timestamp

        out["query_start_time"] = (
            capo_datazone.types._prelude.timestamp._deserialize_json(
                data["queryStartTime"]
            )
        )
    if data.get("queryEndTime") is not None:
        import capo_datazone.types._prelude.timestamp

        out["query_end_time"] = (
            capo_datazone.types._prelude.timestamp._deserialize_json(
                data["queryEndTime"]
            )
        )
    if data.get("totalQueriesProcessed") is not None:
        out["total_queries_processed"] = data["totalQueriesProcessed"]
    if data.get("numQueriesFailed") is not None:
        out["num_queries_failed"] = data["numQueriesFailed"]
    if data.get("errorMessages") is not None:
        import capo_datazone.types.failed_query_processing_error_messages

        out["error_messages"] = (
            capo_datazone.types.failed_query_processing_error_messages._deserialize_json(
                data["errorMessages"]
            )
        )
    return out
