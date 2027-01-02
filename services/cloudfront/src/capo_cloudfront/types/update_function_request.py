"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateFunctionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.function_blob
    import capo_cloudfront.types.function_config
    import capo_cloudfront.types.function_name
    import capo_cloudfront.types.string


class UpdateFunctionRequest(TypedDict, closed=True):
    name: "capo_cloudfront.types.function_name.FunctionName"
    """<p>The name of the function that you are updating.</p>"""
    if_match: "capo_cloudfront.types.string.string"
    """<p>The current version (<code>ETag</code> value) of the function that you are updating, which you can get using <code>DescribeFunction</code>.</p>"""
    function_config: "capo_cloudfront.types.function_config.FunctionConfig"
    """<p>Configuration information about the function.</p>"""
    function_code: "capo_cloudfront.types.function_blob.FunctionBlob"
    """<p>The function code. For more information about writing a CloudFront function, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/writing-function-code.html">Writing function code for CloudFront Functions</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: UpdateFunctionRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.function_config

    capo_cloudfront.types.function_config._serialize_xml(
        value["function_config"], el, "FunctionConfig"
    )
    import capo_cloudfront.types.function_blob

    capo_cloudfront.types.function_blob._serialize_xml(
        value["function_code"], el, "FunctionCode"
    )


def _redact_sensitive(value: UpdateFunctionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "function_code" in value:
        out["function_code"] = "*** Sensitive Data Redacted ***"
    return out
