"""Generated from Smithy shape ``com.amazonaws.connect#CreateTestCaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.test_case_id


class CreateTestCaseResponse(TypedDict, closed=True):
    test_case_id: NotRequired["capo_connect.types.test_case_id.TestCaseId"]
    """<p>The identifier of the test.</p>"""
    test_case_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the test.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTestCaseResponse:
    out: CreateTestCaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("TestCaseId") is not None:
        out["test_case_id"] = data["TestCaseId"]
    if data.get("TestCaseArn") is not None:
        out["test_case_arn"] = data["TestCaseArn"]
    return out
