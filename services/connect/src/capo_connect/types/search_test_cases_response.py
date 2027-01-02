"""Generated from Smithy shape ``com.amazonaws.connect#SearchTestCasesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token2500
    import capo_connect.types.test_case_search_summary_list


class SearchTestCasesResponse(TypedDict, closed=True):
    test_cases: NotRequired[
        "capo_connect.types.test_case_search_summary_list.TestCaseSearchSummaryList"
    ]
    """<p>Information about the test cases.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of test cases which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchTestCasesResponse:
    out: SearchTestCasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TestCases") is not None:
        import capo_connect.types.test_case_search_summary_list

        out["test_cases"] = (
            capo_connect.types.test_case_search_summary_list._deserialize_json(
                data["TestCases"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out


def _redact_sensitive(value: SearchTestCasesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "test_cases" in value:
        import capo_connect.types.test_case_search_summary_list

        out["test_cases"] = (
            capo_connect.types.test_case_search_summary_list._redact_sensitive(
                value["test_cases"]
            )
        )
    return out
