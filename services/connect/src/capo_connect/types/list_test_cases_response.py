"""Generated from Smithy shape ``com.amazonaws.connect#ListTestCasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.test_case_summary_list


class ListTestCasesResponse(TypedDict, closed=True):
    test_case_summary_list: NotRequired[
        "capo_connect.types.test_case_summary_list.TestCaseSummaryList"
    ]
    """<p>Information about the tests.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTestCasesResponse:
    out: ListTestCasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TestCaseSummaryList") is not None:
        import capo_connect.types.test_case_summary_list

        out["test_case_summary_list"] = (
            capo_connect.types.test_case_summary_list._deserialize_json(
                data["TestCaseSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
