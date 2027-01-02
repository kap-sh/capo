"""Generated from Smithy shape ``com.amazonaws.cloudfront#PublishConnectionFunctionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_function_summary


class PublishConnectionFunctionResult(TypedDict, closed=True):
    connection_function_summary: NotRequired[
        "capo_cloudfront.types.connection_function_summary.ConnectionFunctionSummary"
    ]
    """<p>The connection function summary.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PublishConnectionFunctionResult:
    out: PublishConnectionFunctionResult = {}  # type: ignore[typeddict-item]
    child_connection_function_summary = el.find("ConnectionFunctionSummary")
    if child_connection_function_summary is not None:
        import capo_cloudfront.types.connection_function_summary

        out["connection_function_summary"] = (
            capo_cloudfront.types.connection_function_summary._deserialize_xml(
                child_connection_function_summary
            )
        )
    return out
