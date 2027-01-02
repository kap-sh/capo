"""Generated from Smithy shape ``com.amazonaws.athena#QueryExecutionStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.dpu_count
    import capo_athena.types.long
    import capo_athena.types.result_reuse_information
    import capo_athena.types.string


class QueryExecutionStatistics(TypedDict, closed=True):
    engine_execution_time_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The number of milliseconds that the query took to execute.</p>"""
    data_scanned_in_bytes: NotRequired["capo_athena.types.long.Long"]
    """<p>The number of bytes in the data that was queried.</p>"""
    data_manifest_location: NotRequired["capo_athena.types.string.String"]
    """<p>The location and file name of a data manifest file. The manifest file is saved to the Athena query results location in Amazon S3. The manifest file tracks files that the query wrote to Amazon S3. If the query fails, the manifest file also tracks files that the query intended to write. The manifest is useful for identifying orphaned files resulting from a failed query. For more information, see <a href="https://docs.aws.amazon.com/athena/latest/ug/querying.html">Working with Query Results, Output Files, and Query History</a> in the <i>Amazon Athena User Guide</i>.</p>"""
    total_execution_time_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The number of milliseconds that Athena took to run the query.</p>"""
    query_queue_time_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The number of milliseconds that the query was in your query queue waiting for resources. Note that if transient errors occur, Athena might automatically add the query back to the queue.</p>"""
    service_pre_processing_time_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The number of milliseconds that Athena took to preprocess the query before submitting the query to the query engine.</p>"""
    query_planning_time_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The number of milliseconds that Athena took to plan the query processing flow. This includes the time spent retrieving table partitions from the data source. Note that because the query engine performs the query planning, query planning time is a subset of engine processing time.</p>"""
    service_processing_time_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The number of milliseconds that Athena took to finalize and publish the query results after the query engine finished running the query.</p>"""
    result_reuse_information: NotRequired[
        "capo_athena.types.result_reuse_information.ResultReuseInformation"
    ]
    """<p>Contains information about whether previous query results were reused for the query.</p>"""
    dpu_count: NotRequired["capo_athena.types.dpu_count.DpuCount"]
    """<p>The number of Data Processing Units (DPUs) that Athena used to run the query.</p>"""
    dpu_consumed_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The compute that the query consumed, in DPU-milliseconds (the number of DPUs multiplied by the time, in milliseconds, that they were used).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueryExecutionStatistics:
    out: QueryExecutionStatistics = {}  # type: ignore[typeddict-item]
    if data.get("EngineExecutionTimeInMillis") is not None:
        out["engine_execution_time_in_millis"] = data["EngineExecutionTimeInMillis"]
    if data.get("DataScannedInBytes") is not None:
        out["data_scanned_in_bytes"] = data["DataScannedInBytes"]
    if data.get("DataManifestLocation") is not None:
        out["data_manifest_location"] = data["DataManifestLocation"]
    if data.get("TotalExecutionTimeInMillis") is not None:
        out["total_execution_time_in_millis"] = data["TotalExecutionTimeInMillis"]
    if data.get("QueryQueueTimeInMillis") is not None:
        out["query_queue_time_in_millis"] = data["QueryQueueTimeInMillis"]
    if data.get("ServicePreProcessingTimeInMillis") is not None:
        out["service_pre_processing_time_in_millis"] = data[
            "ServicePreProcessingTimeInMillis"
        ]
    if data.get("QueryPlanningTimeInMillis") is not None:
        out["query_planning_time_in_millis"] = data["QueryPlanningTimeInMillis"]
    if data.get("ServiceProcessingTimeInMillis") is not None:
        out["service_processing_time_in_millis"] = data["ServiceProcessingTimeInMillis"]
    if data.get("ResultReuseInformation") is not None:
        import capo_athena.types.result_reuse_information

        out["result_reuse_information"] = (
            capo_athena.types.result_reuse_information._deserialize_json(
                data["ResultReuseInformation"]
            )
        )
    if data.get("DpuCount") is not None:
        out["dpu_count"] = float(data["DpuCount"])
    if data.get("DpuConsumedInMillis") is not None:
        out["dpu_consumed_in_millis"] = data["DpuConsumedInMillis"]
    return out
