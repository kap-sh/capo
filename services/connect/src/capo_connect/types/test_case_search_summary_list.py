"""Generated from Smithy shape ``com.amazonaws.connect#TestCaseSearchSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.test_case

TestCaseSearchSummaryList: TypeAlias = list["capo_connect.types.test_case.TestCase"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestCaseSearchSummaryList:
    import capo_connect.types.test_case

    out: TestCaseSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.test_case._deserialize_json(item))
    return out


def _redact_sensitive(value: TestCaseSearchSummaryList) -> list[Any]:
    import capo_connect.types.test_case

    return [capo_connect.types.test_case._redact_sensitive(item) for item in value]
