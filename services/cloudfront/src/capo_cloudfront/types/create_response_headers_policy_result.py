"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateResponseHeadersPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.response_headers_policy
    import capo_cloudfront.types.string


class CreateResponseHeadersPolicyResult(TypedDict, closed=True):
    response_headers_policy: NotRequired[
        "capo_cloudfront.types.response_headers_policy.ResponseHeadersPolicy"
    ]
    """<p>Contains a response headers policy.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The URL of the response headers policy.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the response headers policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateResponseHeadersPolicyResult:
    out: CreateResponseHeadersPolicyResult = {}  # type: ignore[typeddict-item]
    child_response_headers_policy = el.find("ResponseHeadersPolicy")
    if child_response_headers_policy is not None:
        import capo_cloudfront.types.response_headers_policy

        out["response_headers_policy"] = (
            capo_cloudfront.types.response_headers_policy._deserialize_xml(
                child_response_headers_policy
            )
        )
    return out
