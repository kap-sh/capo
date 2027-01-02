"""Generated from Smithy shape ``com.amazonaws.connect#ListTestCaseExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.test_case_execution_list


class ListTestCaseExecutionsResponse(TypedDict, closed=True):
    test_case_executions: NotRequired[
        "capo_connect.types.test_case_execution_list.TestCaseExecutionList"
    ]
    """<p>An array of test case execution summary objects.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTestCaseExecutionsResponse:
    out: ListTestCaseExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TestCaseExecutions") is not None:
        import capo_connect.types.test_case_execution_list

        out["test_case_executions"] = (
            capo_connect.types.test_case_execution_list._deserialize_json(
                data["TestCaseExecutions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
