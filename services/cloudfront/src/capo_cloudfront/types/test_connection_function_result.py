"""Generated from Smithy shape ``com.amazonaws.cloudfront#TestConnectionFunctionResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_function_test_result


class TestConnectionFunctionResult(TypedDict, closed=True):
    connection_function_test_result: NotRequired[
        "capo_cloudfront.types.connection_function_test_result.ConnectionFunctionTestResult"
    ]
    """<p>The connection function test result.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> TestConnectionFunctionResult:
    out: TestConnectionFunctionResult = {}  # type: ignore[typeddict-item]
    child_connection_function_test_result = el.find("ConnectionFunctionTestResult")
    if child_connection_function_test_result is not None:
        import capo_cloudfront.types.connection_function_test_result

        out["connection_function_test_result"] = (
            capo_cloudfront.types.connection_function_test_result._deserialize_xml(
                child_connection_function_test_result
            )
        )
    return out


def _redact_sensitive(value: TestConnectionFunctionResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "connection_function_test_result" in value:
        import capo_cloudfront.types.connection_function_test_result

        out["connection_function_test_result"] = (
            capo_cloudfront.types.connection_function_test_result._redact_sensitive(
                value["connection_function_test_result"]
            )
        )
    return out
