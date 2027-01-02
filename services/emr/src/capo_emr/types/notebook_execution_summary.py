"""Generated from Smithy shape ``com.amazonaws.emr#NotebookExecutionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date
    import capo_emr.types.notebook_execution_status
    import capo_emr.types.notebook_s3_location_for_output
    import capo_emr.types.xml_string
    import capo_emr.types.xml_string_max_len256


class NotebookExecutionSummary(TypedDict, closed=True):
    notebook_execution_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The unique identifier of the notebook execution.</p>"""
    editor_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The unique identifier of the editor associated with the notebook execution.</p>"""
    notebook_execution_name: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The name of the notebook execution.</p>"""
    status: NotRequired[
        "capo_emr.types.notebook_execution_status.NotebookExecutionStatus"
    ]
    """<p>The status of the notebook execution.</p> <ul> <li> <p> <code>START_PENDING</code> indicates that the cluster has received the execution request but execution has not begun.</p> </li> <li> <p> <code>STARTING</code> indicates that the execution is starting on the cluster.</p> </li> <li> <p> <code>RUNNING</code> indicates that the execution is being processed by the cluster.</p> </li> <li> <p> <code>FINISHING</code> indicates that execution processing is in the final stages.</p> </li> <li> <p> <code>FINISHED</code> indicates that the execution has completed without error.</p> </li> <li> <p> <code>FAILING</code> indicates that the execution is failing and will not finish successfully.</p> </li> <li> <p> <code>FAILED</code> indicates that the execution failed.</p> </li> <li> <p> <code>STOP_PENDING</code> indicates that the cluster has received a <code>StopNotebookExecution</code> request and the stop is pending.</p> </li> <li> <p> <code>STOPPING</code> indicates that the cluster is in the process of stopping the execution as a result of a <code>StopNotebookExecution</code> request.</p> </li> <li> <p> <code>STOPPED</code> indicates that the execution stopped because of a <code>StopNotebookExecution</code> request.</p> </li> </ul>"""
    start_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The timestamp when notebook execution started.</p>"""
    end_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The timestamp when notebook execution started.</p>"""
    notebook_s3_location: NotRequired[
        "capo_emr.types.notebook_s3_location_for_output.NotebookS3LocationForOutput"
    ]
    """<p>The Amazon S3 location that stores the notebook execution input.</p>"""
    execution_engine_id: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The unique ID of the execution engine for the notebook execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NotebookExecutionSummary:
    out: NotebookExecutionSummary = {}  # type: ignore[typeddict-item]
    if data.get("NotebookExecutionId") is not None:
        out["notebook_execution_id"] = data["NotebookExecutionId"]
    if data.get("EditorId") is not None:
        out["editor_id"] = data["EditorId"]
    if data.get("NotebookExecutionName") is not None:
        out["notebook_execution_name"] = data["NotebookExecutionName"]
    if data.get("Status") is not None:
        import capo_emr.types.notebook_execution_status

        out["status"] = (
            capo_emr.types.notebook_execution_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_emr.types.date

        out["start_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_emr.types.date

        out["end_time"] = capo_emr.types.date._deserialize_aws_json_1_1(data["EndTime"])
    if data.get("NotebookS3Location") is not None:
        import capo_emr.types.notebook_s3_location_for_output

        out["notebook_s3_location"] = (
            capo_emr.types.notebook_s3_location_for_output._deserialize_aws_json_1_1(
                data["NotebookS3Location"]
            )
        )
    if data.get("ExecutionEngineId") is not None:
        out["execution_engine_id"] = data["ExecutionEngineId"]
    return out
