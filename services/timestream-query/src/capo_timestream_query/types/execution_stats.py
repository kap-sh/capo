"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ExecutionStats``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.long


class ExecutionStats(TypedDict, closed=True):
    execution_time_in_millis: "capo_timestream_query.types.long.Long"
    """<p>Total time, measured in milliseconds, that was needed for the scheduled query run to complete.</p>"""
    data_writes: "capo_timestream_query.types.long.Long"
    """<p>Data writes metered for records ingested in a single scheduled query run.</p>"""
    bytes_metered: "capo_timestream_query.types.long.Long"
    """<p>Bytes metered for a single scheduled query run.</p>"""
    cumulative_bytes_scanned: "capo_timestream_query.types.long.Long"
    """<p>Bytes scanned for a single scheduled query run.</p>"""
    records_ingested: "capo_timestream_query.types.long.Long"
    """<p>The number of records ingested for a single scheduled query run. </p>"""
    query_result_rows: "capo_timestream_query.types.long.Long"
    """<p>Number of rows present in the output from running a query before ingestion to destination data source.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ExecutionStats:
    out: ExecutionStats = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionTimeInMillis") is not None:
        out["execution_time_in_millis"] = data["ExecutionTimeInMillis"]
    else:
        out["execution_time_in_millis"] = 0
    if data.get("DataWrites") is not None:
        out["data_writes"] = data["DataWrites"]
    else:
        out["data_writes"] = 0
    if data.get("BytesMetered") is not None:
        out["bytes_metered"] = data["BytesMetered"]
    else:
        out["bytes_metered"] = 0
    if data.get("CumulativeBytesScanned") is not None:
        out["cumulative_bytes_scanned"] = data["CumulativeBytesScanned"]
    else:
        out["cumulative_bytes_scanned"] = 0
    if data.get("RecordsIngested") is not None:
        out["records_ingested"] = data["RecordsIngested"]
    else:
        out["records_ingested"] = 0
    if data.get("QueryResultRows") is not None:
        out["query_result_rows"] = data["QueryResultRows"]
    else:
        out["query_result_rows"] = 0
    return out
