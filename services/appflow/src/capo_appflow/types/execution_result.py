"""Generated from Smithy shape ``com.amazonaws.appflow#ExecutionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.error_info
    import capo_appflow.types.long


class ExecutionResult(TypedDict, closed=True):
    error_info: NotRequired["capo_appflow.types.error_info.ErrorInfo"]
    """<p> Provides any error message information related to the flow run. </p>"""
    bytes_processed: NotRequired["capo_appflow.types.long.Long"]
    """<p> The total number of bytes processed by the flow run. </p>"""
    bytes_written: NotRequired["capo_appflow.types.long.Long"]
    """<p> The total number of bytes written as a result of the flow run. </p>"""
    records_processed: NotRequired["capo_appflow.types.long.Long"]
    """<p> The number of records processed in the flow run. </p>"""
    num_parallel_processes: NotRequired["capo_appflow.types.long.Long"]
    """<p>The number of processes that Amazon AppFlow ran at the same time when it retrieved your data.</p>"""
    max_page_size: NotRequired["capo_appflow.types.long.Long"]
    """<p>The maximum number of records that Amazon AppFlow receives in each page of the response from your SAP application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecutionResult:
    out: ExecutionResult = {}  # type: ignore[typeddict-item]
    if data.get("errorInfo") is not None:
        import capo_appflow.types.error_info

        out["error_info"] = capo_appflow.types.error_info._deserialize_json(
            data["errorInfo"]
        )
    if data.get("bytesProcessed") is not None:
        out["bytes_processed"] = data["bytesProcessed"]
    if data.get("bytesWritten") is not None:
        out["bytes_written"] = data["bytesWritten"]
    if data.get("recordsProcessed") is not None:
        out["records_processed"] = data["recordsProcessed"]
    if data.get("numParallelProcesses") is not None:
        out["num_parallel_processes"] = data["numParallelProcesses"]
    if data.get("maxPageSize") is not None:
        out["max_page_size"] = data["maxPageSize"]
    return out
