"""Generated from Smithy shape ``com.amazonaws.connect#ListTestCaseExecutionRecordsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.execution_record_list
    import capo_connect.types.large_next_token


class ListTestCaseExecutionRecordsResponse(TypedDict, closed=True):
    execution_records: NotRequired[
        "capo_connect.types.execution_record_list.ExecutionRecordList"
    ]
    """<p>An array of test case execution record objects.</p>"""
    next_token: NotRequired["capo_connect.types.large_next_token.LargeNextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTestCaseExecutionRecordsResponse:
    out: ListTestCaseExecutionRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionRecords") is not None:
        import capo_connect.types.execution_record_list

        out["execution_records"] = (
            capo_connect.types.execution_record_list._deserialize_json(
                data["ExecutionRecords"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
