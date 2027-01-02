"""Generated from Smithy shape ``com.amazonaws.connect#GetTestCaseExecutionSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.observation_summary
    import capo_connect.types.test_case_execution_status
    import capo_connect.types.timestamp


class GetTestCaseExecutionSummaryResponse(TypedDict, closed=True):
    start_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the test case execution started.</p>"""
    end_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the test case execution ended.</p>"""
    status: NotRequired[
        "capo_connect.types.test_case_execution_status.TestCaseExecutionStatus"
    ]
    """<p>The status of the test case execution.</p>"""
    observation_summary: NotRequired[
        "capo_connect.types.observation_summary.ObservationSummary"
    ]
    """<p>Summary statistics for the test case execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTestCaseExecutionSummaryResponse:
    out: GetTestCaseExecutionSummaryResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("Status") is not None:
        import capo_connect.types.test_case_execution_status

        out["status"] = capo_connect.types.test_case_execution_status._deserialize_json(
            data["Status"]
        )
    if data.get("ObservationSummary") is not None:
        import capo_connect.types.observation_summary

        out["observation_summary"] = (
            capo_connect.types.observation_summary._deserialize_json(
                data["ObservationSummary"]
            )
        )
    return out
