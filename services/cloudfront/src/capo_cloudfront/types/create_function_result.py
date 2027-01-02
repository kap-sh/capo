"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateFunctionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.function_summary
    import capo_cloudfront.types.string


class CreateFunctionResult(TypedDict, closed=True):
    function_summary: NotRequired[
        "capo_cloudfront.types.function_summary.FunctionSummary"
    ]
    """<p>Contains configuration information and metadata about a CloudFront function.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The URL of the CloudFront function. Use the URL to manage the function with the CloudFront API.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the CloudFront function.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateFunctionResult:
    out: CreateFunctionResult = {}  # type: ignore[typeddict-item]
    child_function_summary = el.find("FunctionSummary")
    if child_function_summary is not None:
        import capo_cloudfront.types.function_summary

        out["function_summary"] = (
            capo_cloudfront.types.function_summary._deserialize_xml(
                child_function_summary
            )
        )
    return out
