"""Generated from Smithy shape ``com.amazonaws.connect#TestCaseExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.tag_map
    import capo_connect.types.test_case_execution_id
    import capo_connect.types.test_case_execution_status
    import capo_connect.types.test_case_id
    import capo_connect.types.timestamp


class TestCaseExecution(TypedDict, closed=True):
    start_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the test case execution started.</p>"""
    end_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the test case execution ended.</p>"""
    test_case_execution_id: NotRequired[
        "capo_connect.types.test_case_execution_id.TestCaseExecutionId"
    ]
    """<p>The identifier of the test case execution.</p>"""
    test_case_id: NotRequired["capo_connect.types.test_case_id.TestCaseId"]
    """<p>The identifier of the test case.</p>"""
    test_case_execution_status: NotRequired[
        "capo_connect.types.test_case_execution_status.TestCaseExecutionStatus"
    ]
    """<p>The status of the test case execution.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestCaseExecution:
    out: TestCaseExecution = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        import capo_connect.types.timestamp

        out["start_time"] = capo_connect.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_connect.types.timestamp

        out["end_time"] = capo_connect.types.timestamp._deserialize_json(
            data["EndTime"]
        )
    if data.get("TestCaseExecutionId") is not None:
        out["test_case_execution_id"] = data["TestCaseExecutionId"]
    if data.get("TestCaseId") is not None:
        out["test_case_id"] = data["TestCaseId"]
    if data.get("TestCaseExecutionStatus") is not None:
        import capo_connect.types.test_case_execution_status

        out["test_case_execution_status"] = (
            capo_connect.types.test_case_execution_status._deserialize_json(
                data["TestCaseExecutionStatus"]
            )
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map._deserialize_json(data["Tags"])
    return out
