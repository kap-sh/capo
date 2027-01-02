"""Generated from Smithy shape ``com.amazonaws.connect#DescribeTestCaseResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.test_case


class DescribeTestCaseResponse(TypedDict, closed=True):
    test_case: NotRequired["capo_connect.types.test_case.TestCase"]
    """<p>The test case object containing all test case information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTestCaseResponse:
    out: DescribeTestCaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("TestCase") is not None:
        import capo_connect.types.test_case

        out["test_case"] = capo_connect.types.test_case._deserialize_json(
            data["TestCase"]
        )
    return out


def _redact_sensitive(value: DescribeTestCaseResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "test_case" in value:
        import capo_connect.types.test_case

        out["test_case"] = capo_connect.types.test_case._redact_sensitive(
            value["test_case"]
        )
    return out
