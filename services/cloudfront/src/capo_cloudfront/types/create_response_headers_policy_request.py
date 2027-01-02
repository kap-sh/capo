"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateResponseHeadersPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.response_headers_policy_config


class CreateResponseHeadersPolicyRequest(TypedDict, closed=True):
    response_headers_policy_config: "capo_cloudfront.types.response_headers_policy_config.ResponseHeadersPolicyConfig"
    """<p>Contains metadata about the response headers policy, and a set of configurations that specify the HTTP headers.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateResponseHeadersPolicyRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.response_headers_policy_config

    capo_cloudfront.types.response_headers_policy_config._serialize_xml(
        value["response_headers_policy_config"], el, "ResponseHeadersPolicyConfig"
    )
