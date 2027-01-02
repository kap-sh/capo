"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetFunctionResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.function_blob
    import capo_cloudfront.types.string


class GetFunctionResult(TypedDict, closed=True):
    function_code: NotRequired["capo_cloudfront.types.function_blob.FunctionBlob"]
    """<p>The function code of a CloudFront function.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the CloudFront function.</p>"""
    content_type: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The content type (media type) of the response.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetFunctionResult:
    out: GetFunctionResult = {}  # type: ignore[typeddict-item]
    child_function_code = el.find("FunctionCode")
    if child_function_code is not None:
        import capo_cloudfront.types.function_blob

        out["function_code"] = capo_cloudfront.types.function_blob._deserialize_xml(
            child_function_code
        )
    return out


def _redact_sensitive(value: GetFunctionResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "function_code" in value:
        out["function_code"] = "*** Sensitive Data Redacted ***"
    return out
