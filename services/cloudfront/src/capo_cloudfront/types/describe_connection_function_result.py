"""Generated from Smithy shape ``com.amazonaws.cloudfront#DescribeConnectionFunctionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_function_summary
    import capo_cloudfront.types.string


class DescribeConnectionFunctionResult(TypedDict, closed=True):
    connection_function_summary: NotRequired[
        "capo_cloudfront.types.connection_function_summary.ConnectionFunctionSummary"
    ]
    """<p>The connection function's summary.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the connection function.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DescribeConnectionFunctionResult:
    out: DescribeConnectionFunctionResult = {}  # type: ignore[typeddict-item]
    child_connection_function_summary = el.find("ConnectionFunctionSummary")
    if child_connection_function_summary is not None:
        import capo_cloudfront.types.connection_function_summary

        out["connection_function_summary"] = (
            capo_cloudfront.types.connection_function_summary._deserialize_xml(
                child_connection_function_summary
            )
        )
    return out
