"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetResponseHeadersPolicyConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.response_headers_policy_config
    import capo_cloudfront.types.string


class GetResponseHeadersPolicyConfigResult(TypedDict, closed=True):
    response_headers_policy_config: NotRequired[
        "capo_cloudfront.types.response_headers_policy_config.ResponseHeadersPolicyConfig"
    ]
    """<p>Contains a response headers policy.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the response headers policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetResponseHeadersPolicyConfigResult:
    out: GetResponseHeadersPolicyConfigResult = {}  # type: ignore[typeddict-item]
    child_response_headers_policy_config = el.find("ResponseHeadersPolicyConfig")
    if child_response_headers_policy_config is not None:
        import capo_cloudfront.types.response_headers_policy_config

        out["response_headers_policy_config"] = (
            capo_cloudfront.types.response_headers_policy_config._deserialize_xml(
                child_response_headers_policy_config
            )
        )
    return out
