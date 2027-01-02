"""Generated from Smithy shape ``com.amazonaws.connect#StartTestCaseExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.test_case_execution_id
    import capo_connect.types.test_case_execution_status
    import capo_connect.types.test_case_id


class StartTestCaseExecutionResponse(TypedDict, closed=True):
    test_case_execution_id: NotRequired[
        "capo_connect.types.test_case_execution_id.TestCaseExecutionId"
    ]
    """<p>The identifier of the test case execution.</p>"""
    test_case_id: NotRequired["capo_connect.types.test_case_id.TestCaseId"]
    """<p>The identifier of the test case resource that was executed.</p>"""
    status: NotRequired[
        "capo_connect.types.test_case_execution_status.TestCaseExecutionStatus"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartTestCaseExecutionResponse:
    out: StartTestCaseExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("TestCaseExecutionId") is not None:
        out["test_case_execution_id"] = data["TestCaseExecutionId"]
    if data.get("TestCaseId") is not None:
        out["test_case_id"] = data["TestCaseId"]
    if data.get("Status") is not None:
        import capo_connect.types.test_case_execution_status

        out["status"] = capo_connect.types.test_case_execution_status._deserialize_json(
            data["Status"]
        )
    return out
