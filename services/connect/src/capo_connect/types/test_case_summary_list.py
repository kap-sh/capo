"""Generated from Smithy shape ``com.amazonaws.connect#TestCaseSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.test_case_summary

TestCaseSummaryList: TypeAlias = list[
    "capo_connect.types.test_case_summary.TestCaseSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestCaseSummaryList:
    import capo_connect.types.test_case_summary

    out: TestCaseSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.test_case_summary._deserialize_json(item))
    return out
