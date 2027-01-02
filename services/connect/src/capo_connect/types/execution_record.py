"""Generated from Smithy shape ``com.amazonaws.connect#ExecutionRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.execution_record_status
    import capo_connect.types.execution_record_string
    import capo_connect.types.record_type
    import capo_connect.types.test_case_resource_id
    import capo_connect.types.timestamp


class ExecutionRecord(TypedDict, closed=True):
    observation_id: NotRequired[
        "capo_connect.types.test_case_resource_id.TestCaseResourceId"
    ]
    """<p>The identifier of the execution record.</p>"""
    status: NotRequired[
        "capo_connect.types.execution_record_status.ExecutionRecordStatus"
    ]
    """<p>The status of the action execution.</p>"""
    timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the action was executed.</p>"""
    record: NotRequired[
        "capo_connect.types.execution_record_string.ExecutionRecordString"
    ]
    """<p>The details of the executed record.</p>"""
    record_type: NotRequired["capo_connect.types.record_type.RecordType"]
    """<p>The type of the execution record. Valid values:</p> <ul> <li> <p> <code>INITIATION</code> - The test case execution was requested. If the execution couldn't start, the record includes an error message.</p> </li> <li> <p> <code>EXECUTION_START</code> - The test case execution started.</p> </li> <li> <p> <code>OBSERVATION</code> - An observation in the test case was evaluated.</p> </li> <li> <p> <code>MESSAGE</code> - A message was exchanged during the test, such as a turn between the synthetic customer and your flow.</p> </li> <li> <p> <code>COMPLETION</code> - The test case execution ended. This includes executions that passed, failed, timed out, or were stopped. The record includes the final status.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecutionRecord:
    out: ExecutionRecord = {}  # type: ignore[typeddict-item]
    if data.get("ObservationId") is not None:
        out["observation_id"] = data["ObservationId"]
    if data.get("Status") is not None:
        import capo_connect.types.execution_record_status

        out["status"] = capo_connect.types.execution_record_status._deserialize_json(
            data["Status"]
        )
    if data.get("Timestamp") is not None:
        import capo_connect.types.timestamp

        out["timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["Timestamp"]
        )
    if data.get("Record") is not None:
        out["record"] = data["Record"]
    if data.get("RecordType") is not None:
        import capo_connect.types.record_type

        out["record_type"] = capo_connect.types.record_type._deserialize_json(
            data["RecordType"]
        )
    return out
